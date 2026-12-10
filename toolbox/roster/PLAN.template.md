# tmux plan

Edit the block, then `roster check <this file>` (dry run) and `roster apply <this file>`.
Only the lines inside the ```tmux-plan block are read; `#` starts a comment.

```tmux-plan
server default
  session helloWorld
    window new 2                       # names fall back to helloWorld-w1, -w2
    # window new lead dir ~/unikuklatrix/nablarva
    # window rename OLD NEW
    # window kill NAME-or-@id
    # view WINDOW as view-WINDOW       # last line only: attaches this terminal
```
