
import type { NetworkNode } from "../types/network";

interface Props {
  node: NetworkNode | null;
}

export default function DetailsPanel({ node }: Props) {
  if (!node) {
    return (
      <aside className="details-panel">
        <h2>Node details</h2>

        <div className="empty-details">
          <span aria-hidden="true">◎</span>
          <p>Select a node on the network graph.</p>
          <p>
            Its information, modeled weaknesses and
            defensive recommendations will appear here.
          </p>
        </div>
      </aside>
    );
  }

  return (
    <aside className="details-panel">
      <p className="eyebrow">SELECTED NODE</p>

      <h2>{node.label}</h2>

      <p className="muted">{node.description}</p>

      <dl className="node-information">
        <dt>Node ID</dt>
        <dd>{node.id}</dd>

        <dt>Type</dt>
        <dd>{node.type}</dd>

        <dt>Criticality</dt>
        <dd>{node.criticality}/5</dd>

        <dt>Entry point</dt>
        <dd>{node.is_entry_point ? "Yes" : "No"}</dd>
      </dl>

      <h3>
        Modeled weaknesses ({node.weaknesses.length})
      </h3>

      {node.weaknesses.length === 0 && (
        <p className="muted">
          No weaknesses are documented in the supplied data.
          This does not establish that the node is secure.
        </p>
      )}

      {node.weaknesses.map((weakness, index) => (
        <article
          className="weakness-card"
          key={`${weakness.name}-${index}`}
        >
          <div className="weakness-heading">
            <strong>{weakness.name}</strong>

            <span
              className={
                weakness.severity >= 4
                  ? "severity-high"
                  : "severity-normal"
              }
            >
              {weakness.severity}/5
            </span>
          </div>

          <p>{weakness.description}</p>

          <div className="mitigation-box">
            <strong>Defensive recommendation</strong>

            <p>
              {weakness.mitigation ||
                "No recommendation supplied."}
            </p>
          </div>
        </article>
      ))}
    </aside>
  );
}
