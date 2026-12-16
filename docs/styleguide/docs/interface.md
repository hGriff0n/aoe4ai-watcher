# Writing the interface docs

Agents in other repos (aoe4-ai) read `docs/interface.md` and only the files reachable from it through links. Two rules hold on every doc change that touches that set:

- **Narrow links.** `interface.md`, and every doc reachable from it, links to the specific file or section the reader needs: never to a `readme.md` index or a directory. Adding a link to a doc puts that doc in the set, so check its links too.
- **Complete.** Everything that crosses the boundary is in `interface.md` or a file it links to directly: the Watcher's and the agent script's arguments, the config file, files and their formats, IPC messages and the library API. A change to any of them updates `interface.md` in the same change.

Done when the diff's boundary changes are all covered and every doc reachable from `interface.md` keeps narrow links.
