# Proposed Registry Entry

Keeping the existing `AGENT_REGISTRY.md` table headers, add this row to the relevant table:

```markdown
| animasyon-uretim-agent | `agents/animasyon-uretim-agent/` | Technical gate 100%, Source+manifest+QA delivery 100%, Revisions outside golden 0, Unapproved overwrites 0 | INTAKE_ASSET_AUDIT, REFERENCE_MEASURE, MOTION_QUALITY, REMOTION_BUILD, REVISION_PATCH, ALPHA_RENDER, VISUAL_QA | Request-based (animation production/revision request) | Active (native `.claude/agents/animasyon-uretim-agent.md`; isolated Remotion source; ProRes 4444 master + VP9 alpha; MATCH_REFERENCE does not close without user approval) |
```

If the row already exists, do not silently add a second entry; report the difference.
