# GPT-Vis — AI-Generated Visualizations

## Contents

1. Purpose and selection
2. Renderer and supporting-skill installation
3. Implementation workflow
4. Data integrity
5. AI and frontend integration
6. Deployment and verification
7. Official references

## 1. Purpose and selection

Use GPT-Vis when an AI assistant needs to generate visualizations dynamically from user questions and verified data.

Choose tools by task:
- Ant Design Charts: predefined application charts.
- G2: custom visualization grammar and interactions.
- S2: multidimensional analytical tables.
- GPT-Vis: visualizations generated during AI interactions.
- Ant Design X: conversation interface hosting those visualizations.

Do not replace every existing chart with GPT-Vis. GPT-Vis can be used outside React; inspect the installed release's supported integration rather than requiring React solely for its renderer.

## 2. Renderer and supporting-skill installation

Inspect the project and current package metadata first:

```bash
npm view @antv/gpt-vis version engines peerDependencies
```

Select a compatible release, install it with the project's package manager, and retain the lockfile. The command below identifies the package; pin the selected version during implementation:

```bash
npm install @antv/gpt-vis
```

Install the official visualization skill for the coding agent:

```bash
npx skills add https://github.com/antvis/GPT-Vis --agent codex
```

Inspect the discovered skills and select chart-visualization when available. Read its actual SKILL.md and referenced syntax documentation before using it. Install once in the intended project/user environment and verify discovery; do not assume another computer has the skill.

Installing the renderer does not install the agent skill. Installing the agent skill does not configure the application's runtime AI backend. Instructions installed in Codex are not automatically included in the application's model prompts; integrate the required syntax guidance separately when implementing runtime generation.

Verify the installed release's API and syntax. Do not mix older React examples with a different framework-independent API. If the source skill cannot be retrieved, report the limitation and use the available official docs without claiming that the skill was installed or read.

## 3. Implementation workflow

1. Identify the user's analytical question.
2. Resolve the metric, dimensions, period, units, and permissions.
3. Obtain verified data through the application's authorized backend.
4. Select an appropriate supported chart type.
5. Generate visualization syntax using the official skill guidance.
6. Validate the specification and its data before rendering.
7. Render through GPT-Vis inside the application or AI conversation.
8. Display the source, filter context, units, and data refresh time.

GPT-Vis renders visualizations. It does not query databases, define business metrics, or verify numerical accuracy.

## 4. Data integrity

- Never invent missing data or silently replace null with zero.
- Preserve backend values, precision, negative values, and units.
- Prefer binding verified backend data to generated chart configuration where the installed renderer supports that separation.
- If generated syntax embeds values, compare them with the source data before treating the result as final.
- Do not sum snapshot balances across time or aggregate mixed units/currencies.
- Use backend aggregation for large transaction datasets.
- Keep chart and table filter scopes consistent.

## 5. AI and frontend integration

- Use Ant Design X for conversation UI when required.
- Keep model credentials and database access on the backend.
- Use validated structured queries or approved tools.
- Enforce authorization server-side for every data request.
- Treat generated specifications, links, and content as untrusted.
- Reject unsupported chart types and invalid fields with useful feedback.
- Show loading, empty, error, canceled, and completed states.
- For streaming, distinguish provisional output from the final result.
- Support cancellation and prevent stale responses from replacing the current visualization.
- Bound specification size and data volume to the application's requirements.
- Follow the installed renderer's resize and cleanup APIs.
- Provide a readable table or textual alternative.

## 6. Deployment and verification

- Bundle required runtime assets with the application.
- Do not depend on demo data or external CDN assets at runtime.
- If offline/internal-only operation is required, test rendering with external network access blocked. This does not make a remote AI provider available offline.
- Verify totals and plotted values against the source response.
- Test malformed/incomplete syntax and unsupported requests.
- Test streaming, cancellation, resizing, navigation, and cleanup.
- Check accessibility, theme consistency, and production bundle size.
- Report actual installed versions, skills used, and checks performed.

## 7. Official references

- Website, documentation, and installation: https://gpt-vis.antv.vision/
- Repository and agent skill: https://github.com/antvis/GPT-Vis
