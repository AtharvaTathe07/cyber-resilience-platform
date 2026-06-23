import React, { useEffect, useState } from "react";
import CytoscapeComponent from "react-cytoscapejs";

export default function LiveAttackGraph() {
  const [elements, setElements] = useState([]);

  useEffect(() => {
    const ws = new WebSocket("ws://localhost:8000/soc/ws/soc");

    ws.onopen = () => {
      ws.send(JSON.stringify({
        question: "Simulate active cyber attack",
        start_node: "user_1"
      }));
    };

    ws.onmessage = (event) => {
      const msg = JSON.parse(event.data);

      if (msg.type === "node_update") {
        setElements((prev) => [
          ...prev,
          {
            data: {
              id: msg.node,
              label: msg.node,
              color: msg.color
            }
          }
        ]);
      }
    };

    return () => ws.close();
  }, []);

  return (
    <CytoscapeComponent
      elements={elements}
      style={{ width: "100%", height: "600px" }}
      stylesheet={[
        {
          selector: "node",
          style: {
            label: "data(label)",
            "background-color": "data(color)"
          }
        }
      ]}
    />
  );
}
