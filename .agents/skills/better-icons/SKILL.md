---
name: better-icons
description: Search, retrieve, and integrate consistent icons using Better Icons and
  Iconify. Use for choosing UI icons, retrieving verified SVGs, matching icon collections,
  or explicit better-icons requests.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# Better Icons

Search and retrieve icons through Iconify; verify current collection availability when needed.

## ChatGPT environment and workflow

This installs guidance, not an MCP server or global CLI. Check which tools and executables are actually available before use. Never claim icon MCP tools are connected merely because this skill is installed.

1. Inspect the project's existing icon library, wrappers, framework, and visual style. Reuse that library when it fits.
2. Prefer connected icon MCP tools only when exposed in the session. Otherwise use an existing better-icons executable or the on-demand CLI `npx --yes better-icons` if shell execution and package/network access are available. Do not globally install software or alter other agents' configuration merely to use this skill.
3. If the CLI cannot be downloaded or icon services are blocked, use locally installed icon packages/assets or available authoritative sources. Explain the limitation; do not invent icon IDs or SVG path data.
4. Search by meaning and collection; confirm returned IDs before retrieval. Keep one coherent stroke/fill family rather than mixing arbitrary sets.
5. Retrieve only the selected icons. Prefer currentColor and a consistent size. Inspect fetched SVG and exclude scripts, unsafe external references, and untrusted executable markup.
6. Integrate through the project's component conventions, preserve viewBox, and deduplicate shared assets. Review sync_icon changes rather than blindly overwriting an existing file.
7. Hide decorative SVGs from assistive technology. Label icon-only controls on their semantic button/link and provide focus styling.
8. Check each collection's own license and brand restrictions; the tool's MIT license does not automatically license every returned icon.
9. Verify build/type checks where applicable and inspect alignment, contrast, keyboard labels, and rendering. Report the actual integration and which checks ran.

Read [source notes](references/source.md) for provenance. Fetch current CLI help before using optional flags. Do not run setup/login during skill installation.

## CLI

```bash
# Search icons
better-icons search <query> [--prefix <prefix>] [--limit <n>] [--json]

# Search and download all found icons as SVG files
better-icons search <query> -d [dir] [--color <color>] [--size <px>]

# Get icon SVG (outputs to stdout)
better-icons get <icon-id> [--color <color>] [--size <px>] [--json]

# Setup MCP server for AI agents
better-icons setup [-a cursor,claude-code] [-s global|project]
```

## Examples

```bash
better-icons search arrow --limit 10
better-icons search home --json | jq '.icons[0]'
better-icons get lucide:home > icon.svg
better-icons get mdi:home --color '#333' --json

# Batch download all search results
better-icons search arrow -d              # saves to ./icons/
better-icons search check -d ./my-icons   # saves to ./my-icons/
better-icons search star -d -c '#000' -s 24 --limit 64
```

## Icon ID Format

`prefix:name` - e.g., `lucide:home`, `mdi:arrow-right`, `heroicons:check`

## Popular Collections

`lucide`, `mdi`, `heroicons`, `tabler`, `ph`, `ri`, `solar`, `iconamoon`

---

## MCP Tools (for AI agents)

| Tool | Description |
|------|-------------|
| `search_icons` | Search across all libraries |
| `get_icon` | Get single icon SVG |
| `get_icons` | Batch retrieve multiple icons |
| `list_collections` | Browse available icon sets |
| `recommend_icons` | Smart recommendations for use cases |
| `find_similar_icons` | Find variations across collections |
| `sync_icon` | Add icon to project file |
| `scan_project_icons` | List icons in project |

## TypeScript Interfaces

```typescript
interface SearchIcons {
  query: string
  limit?: number        // 1-999, default 32
  prefix?: string       // e.g., 'mdi', 'lucide'
  category?: string     // e.g., 'General', 'Emoji'
}

interface GetIcon {
  icon_id: string       // 'prefix:name' format
  color?: string        // e.g., '#ff0000', 'currentColor'
  size?: number         // pixels
}

interface GetIcons {
  icon_ids: string[]    // max 20
  color?: string
  size?: number
}

interface RecommendIcons {
  use_case: string      // e.g., 'navigation menu'
  style?: 'solid' | 'outline' | 'any'
  limit?: number        // default 10
}

interface SyncIcon {
  icons_file: string    // absolute path
  framework: 'react' | 'vue' | 'svelte' | 'solid' | 'svg'
  icon_id: string
  component_name?: string
}
```

## API

All icons from `https://api.iconify.design`
