"""A real separate process for the race tests: publish or bind through seatrec_write, many times.

argv[1] is a JSON object: {"tool": dir, "do": "publish"|"bind", "seat", "n", ...}. Prints one JSON line:
{"accepted": k, "rejected": [reasons...]}.
"""
import json
import sys

job = json.loads(sys.argv[1])
sys.path.insert(0, job["tool"])
import seatrec_write as w  # noqa: E402

accepted, rejected = 0, []
for i in range(job["n"]):
    try:
        if job["do"] == "bind":
            with w.SeatLock(job["seat"], 10, create=True):
                w.bind_parts(job["seat"], dict(job["binding"]))
        else:
            gen = job.get("gen")
            if gen is None:  # follow the record, as a producer that learned its generation just now
                gen = (w.read_part(w.part_path(job["seat"], "runtime")) or {}).get("generation")
            observed = {k.replace("{i}", str(i)): (gen if v == "{gen}" else v) for k, v in job["observed"].items()}
            w.publish(job["seat"], gen, job["producer"], job["refresh"], job["source"], observed, job["sid"],
                      lock_wait=10)
        accepted += 1
    except w.Refused as e:
        rejected.append(str(e))
print(json.dumps({"accepted": accepted, "rejected": rejected}))
