---
name: query-vault
description: Search an Obsidian vault by meaning with the embedding-viewer plugin, or rebuild its index. Use to find notes on a topic or link targets for bare entity names.
---

Work from the vault root. Pick queries by intent:

- **Direct search:** the requested terms. Periodic notes count.
- **Link discovery:** only unlinked names of possessions, places visited, projects or products. If there are none, skip the lookup.

Read `apiPort` from `.obsidian/plugins/embedding-viewer/data.json` (default `27123`). POST `{"query":"...","limit":5}` to `http://127.0.0.1:<port>/search` per query. Keep results with `similarity >= 0.4`. If the API fails, search filenames and note text instead.

Read each hit and return only the paths that truly match. A note that merely mentions a name isn't its link target.

To rebuild the index, POST to `/rebuild` on the same port, adding `?force=true` for a full rebuild. It returns 202 and runs in the background.
