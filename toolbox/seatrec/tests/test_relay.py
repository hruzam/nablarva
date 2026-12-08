"""relay.py's tests: rendering from fixture records, then the relay process on a private tmux server.

Fixture records are real part files written through piece 1's writer (and, for escapes, a hand-damaged value the
writer itself would never let in). The reader's tmux call is replaced in-process for the rendering tests. The
process tests run the relay in a pane of a private server (-S a socket in the temp dir), never another.
"""
import os
from pathlib import Path
import sys
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import privtmux as pt  # noqa: E402
import test_seatrec as t1  # noqa: E402

w, seatrec = t1.w, t1.seatrec
import relay  # noqa: E402  (privtmux / test_seatrec put the tool dir on sys.path)

NOW = 1_800_000_000.0
SID = t1.SID_A
OTHER_SID = t1.SID_B


def text_width(s):
    return relay.text_width(s)


class Render(t1.Base):

    def make(self, task="X2 build the relay pane", job="builder", stale_status=False, conflict=False, escapes=False):
        """Seat alpha, generation 1, pane %5 on a synthetic socket; owned part set 3 minutes ago; the status line
        12 s ago (or 100 s ago: past its refresh of 30 s); a hook 12 s ago."""
        self.bind_direct("alpha", socket="/nonexistent/seatrec-relay/s", pane="%5")
        w.owned_set("alpha", {"task": task, "msg_state": "accepted", "caption.job": job, "wake_mode": "reactive",
                              "timer_kind": "budget", "timer_until": int(NOW + 750)}, now=NOW - 180)
        w.publish("alpha", 1, "statusline", 30, "statusline", {"model": "Synthetic Model"}, SID,
                  now=NOW - (100 if stale_status else 12))
        w.publish("alpha", 1, "hook", "event", "hook:UserPromptSubmit", {"state": "working"}, SID, now=NOW - 12)
        if conflict:
            w.owned_set("alpha", {"binding.native_id": OTHER_SID}, now=NOW - 60)
        if escapes:
            path = w.part_path("alpha", "owned")
            ow = w.read_part(path)
            ow["fields"]["task"]["value"] = "\x1b]0;owned title\x07build \x1b[31mred\x1b[0m\x9b2J‮\x07 done"
            ow["fields"]["caption.job"]["value"] = "j\x1bPdcs\x1b\\ob"
            w.write_part(path, ow)

    def report(self, tmux_ok=True, expect_gen=1):
        row = "%%5\t%d\tclaude\talpha\t1\t0\n" % os.getpid()  # the reader's 6 columns, pane_dead last
        fake = (lambda *a, **k: (True, row, "")) if tmux_ok else (lambda *a, **k: (False, "", "synthetic failure"))
        with mock.patch.object(w, "tmux", fake):
            return seatrec.evaluate("alpha", expect_gen, now=NOW)

    def rows(self, width, **kw):
        tmux_ok = kw.pop("tmux_ok", True)
        self.make(**kw)
        return relay.render_rows(self.report(tmux_ok=tmux_ok), width)

    def assert_fits(self, rows, width):
        self.assertLessEqual(len(rows), 3)
        for r in rows:
            self.assertLessEqual(text_width(r), width, r)
            self.assertTrue(all(ch.isprintable() for ch in r), repr(r))

    def test_a_live_seat_at_two_widths(self):
        r = self.report_after_make()
        self.assertEqual(r["unknowns"], [])
        wide, narrow = relay.render_rows(r, 120), relay.render_rows(r, 50)
        for rows, width in ((wide, 120), (narrow, 50)):
            self.assert_fits(rows, width)
            self.assertEqual(len(rows), 3)
        self.assertEqual(wide[0], "task X2 build the relay pane 3m · msg accepted 3m · job builder 3m")
        self.assertEqual(wide[1], "alpha gen 1 %s · working 12s · id 00000000 12s · wake reactive 3m"
                         % seatrec.fmt_age(NOW - self.part("alpha", "runtime")["bound_at"]))
        self.assertEqual(wide[2], "timer budget until %s · 12:30 left · set 3m"
                         % time.strftime("%H:%M", time.localtime(NOW + 750)))
        # 50 columns: the job word does not fit whole, so it is left out, not cut
        self.assertEqual(narrow[0], "task X2 build the relay pane 3m · msg accepted 3m")
        self.assertTrue(narrow[1].endswith("…"))
        self.assertEqual(len(narrow[1]), 50)

    def report_after_make(self, **kw):
        self.make(**kw)
        return self.report()

    def test_unknown_words_exact_and_first_at_both_widths(self):
        r = self.report_after_make(stale_status=True, conflict=True)
        words = [u[0] for u in r["unknowns"]]
        self.assertEqual(sorted(set(words)), ["glue silent", "identity unconfirmed"])
        for width in (50, 120):
            rows = relay.render_rows(r, width)
            self.assert_fits(rows, width)
            self.assertTrue(rows[1].startswith("glue silent · identity unconfirmed · alpha gen 1"), rows[1])
        wide = relay.render_rows(r, 120)[1]
        self.assertIn("· working 12s · id 00000000 12s · wake reactive 3m", wide)
        self.assertIn("glue silent", [u[0] for u in r["unknowns"]])

    def test_tmux_call_failed_is_shown_in_its_words(self):
        self.make()
        r = self.report(tmux_ok=False)
        rows = relay.render_rows(r, 120)
        self.assertTrue(rows[1].startswith("tmux call failed · alpha gen 1"), rows[1])
        self.assert_fits(relay.render_rows(r, 50), 50)

    def test_escapes_in_record_values_are_stripped(self):
        for width in (50, 120):
            for kind in ("runtime", "owned", "lock"):
                p = Path(w.part_path("alpha", kind))
                if p.exists():
                    p.unlink()
            rows = self.rows(width, escapes=True)
            self.assert_fits(rows, width)
            joined = "".join(rows)
            for bad in ("\x1b", "\x07", "\x9b", "‮", "owned title\x07", "[31m", "dcs"):
                self.assertNotIn(bad, joined)
        wide = self.rows_again(120)
        self.assertTrue(wide[0].startswith("task build red done 3m · msg accepted 3m · job job 3m"), wide[0])

    def rows_again(self, width):
        return relay.render_rows(self.report(), width)

    def test_no_timer_and_no_task(self):
        self.bind_direct("alpha", socket="/nonexistent/seatrec-relay/s", pane="%5")
        rows = relay.render_rows(self.report(), 120)
        self.assertEqual(rows[0], "no task · msg -")
        self.assertEqual(rows[2], "no timer")
        w.owned_set("alpha", {"timer_kind": "none"}, now=NOW - 30)
        self.assertEqual(relay.render_rows(self.report(), 120)[2], "no timer 30s")
        w.owned_set("alpha", {"timer_kind": "wake", "timer_until": int(NOW - 80)}, now=NOW - 5)
        self.assertEqual(relay.render_rows(self.report(), 120)[2], "timer wake at %s · over by 01:20 · set 5s"
                         % time.strftime("%H:%M", time.localtime(NOW - 80)))

    def test_a_missing_record_reads_unnamed(self):
        r = seatrec.evaluate("nobody", 1, now=NOW)
        rows = relay.render_rows(r, 120)
        self.assertTrue(rows[1].startswith("unnamed · identity unconfirmed · nobody no record"), rows[1])

    def test_rows_follow_the_pane_height_and_wide_characters(self):
        self.make(task="寿司" * 30)
        r = self.report()
        self.assertEqual(len(relay.render_rows(r, 50, height=2)), 2)
        self.assertEqual(len(relay.render_rows(r, 50, height=1)), 1)
        rows = relay.render_rows(r, 50)
        self.assert_fits(rows, 50)
        self.assertTrue(rows[0].endswith("…"))


# ---------------------------------------------------------------- the relay process on a private server

@unittest.skipUnless(pt.REAL_TMUX, "tmux is not installed")
class RelayProcess(pt.Server):

    def setUp(self):
        super().setUp()
        (self.tmp / "launch.sh").write_text(t1.LAUNCHER)
        (self.tmp / "claude.sh").write_text(t1.FAKE_CLAUDE)

    def launch(self, name, width=100):
        go, fifo = self.tmp / ("go." + name), self.tmp / ("fifo." + name)
        os.mkfifo(fifo)
        cmd = self.env_cmd() + ["bash", str(self.tmp / "launch.sh"), str(go), str(fifo), str(self.tmp / "claude.sh")]
        if not Path(self.socket).exists():
            self.tmux("-f", "/dev/null", "new-session", "-d", "-x", str(width), "-y", "14", "-s", "t", "-n", name, *cmd)
            pane = self.fmt("t:" + name, "#{pane_id}")
        else:
            pane = self.tmux("new-window", "-d", "-P", "-F", "#{pane_id}", "-t", "t", "-n", name, *cmd)
        self.tmux("set-option", "-w", "-t", pane, "remain-on-exit", "on")  # a dead relay keeps its exit status
        self.wait(lambda: self.command(pane) == "bash", "the launcher")
        return pane, go, fifo

    def seat(self, width=100):
        pane, go, fifo = self.launch("one", width)
        p = self.cli("bind", "alpha", "--socket", self.socket, "--pane", pane, "--cli", "claude")
        self.assertEqual(p.returncode, 0, p.stderr)
        go.touch()
        self.wait(lambda: self.command(pane) == "claude", "the stand-in CLI")
        return pane, fifo

    def relay(self, cli_pane, gen=1, interval=0.3, extra_env=None):
        rp = self.tmux("split-window", "-v", "-l", "3", "-d", "-t", cli_pane, "-P", "-F", "#{pane_id}",
                       *self.relay_cmd("alpha", gen, interval, extra_env))
        self.wait(lambda: any("alpha gen" in l for l in self.capture(rp)), "the relay's first render")
        return rp

    def history(self, pane):
        """The dead pane's lines with its history: tmux scrolls the screen once to print 'Pane is dead'."""
        return self.tmux("capture-pane", "-p", "-S", "-50", "-t", pane, check=False).split("\n")

    def test_exits_when_the_cli_pane_is_killed(self):
        cli, _ = self.seat()
        rp = self.relay(cli)
        time.sleep(1)
        self.assertIsNone(self.dead_status(rp))
        self.tmux("kill-pane", "-t", cli)
        self.wait(lambda: self.dead_status(rp) is not None, "the relay to exit")
        self.assertEqual(self.dead_status(rp), relay.EXIT_GONE)
        self.assertIn("relay stopped: pane absent", self.history(rp))

    def test_exits_on_rebound(self):
        cli, _ = self.seat()
        rp = self.relay(cli)
        other, _, _ = self.launch("two")
        self.assertEqual(self.cli("bind", "alpha", "--socket", self.socket, "--pane", other, "--cli",
                                  "claude").returncode, 0)  # generation 2
        self.wait(lambda: self.dead_status(rp) is not None, "the relay to exit")
        self.assertEqual(self.dead_status(rp), relay.EXIT_REBOUND)
        self.assertIn("relay stopped: rebound", self.history(rp))

    def wrapper(self):
        """A logging tmux on PATH for the relay: fails while tmux.fail exists; answers list-panes with no pane while
        the number in tmux.absent is above 0 (one less each time)."""
        wrap = self.tmp / "wrapbin"
        wrap.mkdir()
        self.log, self.flag, self.absent = self.tmp / "tmux.log", self.tmp / "tmux.fail", self.tmp / "tmux.absent"
        (wrap / "tmux").write_text(
            "#!/bin/sh\n"
            "printf '%%s\\n' \"$*\" >> %(log)s\n"
            "if [ -e %(flag)s ]; then echo 'synthetic failure' >&2; exit 1; fi\n"
            "n=$(cat %(absent)s 2>/dev/null || echo 0)\n"
            "case \"$*\" in *' list-panes '*) if [ \"$n\" -gt 0 ]; then echo $((n - 1)) > %(absent)s; "
            "echo absent-served >> %(log)s; exit 0; fi ;; esac\n"
            "exec %(real)s \"$@\"\n" % dict(log=self.log, flag=self.flag, absent=self.absent, real=pt.REAL_TMUX))
        (wrap / "tmux").chmod(0o755)
        return {"PATH": "%s:%s" % (wrap, self.env.get("PATH", ""))}

    def calls(self):
        return [c for c in self.log.read_text().splitlines() if c != "absent-served"]

    def test_survives_tmux_call_failed_never_sends_keys_and_writes_nothing(self):
        cli, _ = self.seat()
        env = self.wrapper()
        before = sorted((p.name, p.stat().st_mtime_ns) for p in self.state.iterdir())
        rp = self.relay(cli, extra_env=env)
        self.flag.touch()
        self.wait(lambda: any(l.startswith("tmux call failed · glue silent · ") for l in self.capture(rp)),
                  "tmux call failed on screen")
        time.sleep(1.0)  # several failed renders
        self.assertIsNone(self.dead_status(rp))
        self.flag.unlink()
        self.wait(lambda: any(l.startswith("glue silent · identity unconfirmed · alpha gen 1")
                              for l in self.capture(rp)), "the relay to render normally again")
        self.assertIsNone(self.dead_status(rp))
        calls = self.calls()
        self.assertGreater(len(calls), 3)
        for c in calls:  # the reader's list-panes only; never send-keys
            self.assertTrue(c.startswith("-S %s list-panes -a " % self.socket), c)
            self.assertNotIn("send-keys", c)
        after = sorted((p.name, p.stat().st_mtime_ns) for p in self.state.iterdir())
        self.assertEqual(before, after)

    def test_pane_absent_must_hold_for_three_reads(self):
        cli, _ = self.seat()
        env = self.wrapper()
        rp = self.relay(cli, interval=1.0, extra_env=env)
        self.absent.write_text("2")  # two reads without the pane, then it is back
        self.wait(lambda: any(l.startswith("pane absent · ") for l in self.capture(rp)), "pane absent shown")
        self.wait(lambda: self.absent.read_text().strip() == "0", "both absent reads served")
        self.wait(lambda: any(l.startswith("glue silent · identity unconfirmed · alpha gen 1")
                              for l in self.capture(rp)), "the relay back to normal")
        self.assertIsNone(self.dead_status(rp))
        self.absent.write_text("3")  # three in a row: the relay exits
        self.wait(lambda: self.dead_status(rp) is not None, "the relay to exit", timeout=20)
        self.assertEqual(self.dead_status(rp), relay.EXIT_GONE)
        self.assertEqual(self.absent.read_text().strip(), "0")
        self.assertIn("relay stopped: pane absent", self.history(rp))

    def test_rebound_exits_on_the_first_read(self):
        cli, _ = self.seat()
        env = self.wrapper()
        rp = self.relay(cli, interval=1.0, extra_env=env)
        other, _, _ = self.launch("two")
        with open(self.log, "a") as f:
            f.write("MARK\n")
        self.assertEqual(self.cli("bind", "alpha", "--socket", self.socket, "--pane", other, "--cli",
                                  "claude").returncode, 0)
        self.wait(lambda: self.dead_status(rp) is not None, "the relay to exit")
        self.assertEqual(self.dead_status(rp), relay.EXIT_REBOUND)
        after_mark = self.calls()[self.calls().index("MARK") + 1:]
        self.assertEqual(len([c for c in after_mark if " list-panes " in c]), 1, after_mark)

    def test_a_dead_pane_kept_by_remain_on_exit_exits_the_relay(self):
        cli, fifo = self.seat()
        self.tmux("set-option", "-p", "-t", cli, "remain-on-exit", "on")
        rp = self.relay(cli)
        fd = os.open(fifo, os.O_WRONLY)
        os.write(fd, b"exit 0\n")
        os.close(fd)
        self.wait(lambda: self.fmt(cli, "#{pane_dead}") == "1", "the CLI pane dead and kept")
        self.wait(lambda: self.dead_status(rp) is not None, "the relay to exit")
        self.assertEqual(self.dead_status(rp), relay.EXIT_GONE)

    def test_a_resize_re_renders_to_the_new_width(self):
        cli, _ = self.seat(width=100)
        task = "t" + "x" * 59  # row 1 is then 86 columns: whole at 100, cut at 60
        p = self.cli("state-set", "alpha", "task=" + task, "msg_state=accepted")
        self.assertEqual(p.returncode, 0, p.stderr)
        rp = self.relay(cli, interval=60)  # no timed render during the test: only the resize can redraw
        self.wait(lambda: self.capture(rp)[0].startswith("task " + task), "the full row 1")
        self.assertNotIn("…", self.capture(rp)[0])
        self.tmux("resize-window", "-t", "t:one", "-x", "60")
        self.wait(lambda: self.capture(rp)[0].endswith("…"), "row 1 cut at the new width")
        row = self.capture(rp)[0]
        self.assertEqual(text_width(row), 60)
        self.assertTrue(row.startswith("task " + task[:20]))
        self.tmux("resize-window", "-t", "t:one", "-x", "100")
        self.wait(lambda: "msg accepted" in self.capture(rp)[0], "row 1 whole again")
        self.assertIsNone(self.dead_status(rp))


if __name__ == "__main__":
    unittest.main()
