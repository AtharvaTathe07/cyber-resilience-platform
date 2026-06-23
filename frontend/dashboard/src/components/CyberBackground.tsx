"use client";

import { motion } from "framer-motion";

const nodes = [
  { x: 10, y: 20 },
  { x: 30, y: 60 },
  { x: 50, y: 30 },
  { x: 70, y: 70 },
  { x: 90, y: 25 },
  { x: 80, y: 50 },
  { x: 20, y: 80 },
];

export default function CyberBackground() {
  return (
    <div className="fixed inset-0 overflow-hidden pointer-events-none z-0 opacity-40">

      <svg
        className="absolute inset-0 w-full h-full"
        preserveAspectRatio="none"
      >
        {nodes.map((node, i) =>
          nodes.slice(i + 1).map((target, j) => (
            <line
              key={`${i}-${j}`}
              x1={`${node.x}%`}
              y1={`${node.y}%`}
              x2={`${target.x}%`}
              y2={`${target.y}%`}
              stroke="rgba(0,255,255,0.08)"
              strokeWidth="1"
            />
          ))
        )}
      </svg>

      {nodes.map((node, i) => (
        <div
          key={i}
          className="absolute w-3 h-3 rounded-full bg-cyan-400 shadow-[0_0_15px_cyan]"
          style={{
            left: `${node.x}%`,
            top: `${node.y}%`,
          }}
        />
      ))}

      {[...Array(12)].map((_, i) => (
        <motion.div
          key={i}
          className="absolute w-2 h-2 rounded-full bg-red-500 shadow-[0_0_20px_red]"
          initial={{
            left: `${10 + i * 7}%`,
            top: `${20 + (i % 5) * 10}%`,
          }}
          animate={{
            left: [`${10 + i * 7}%`, `${80 - i * 3}%`],
            top: [
              `${20 + (i % 5) * 10}%`,
              `${60 + (i % 4) * 5}%`,
            ],
          }}
          transition={{
            duration: 4 + i,
            repeat: Infinity,
            ease: "linear",
          }}
        />
      ))}

      <div className="absolute right-10 bottom-10 w-[500px] h-[500px] rounded-full border border-cyan-500/10">

        <motion.div
          className="absolute inset-0 rounded-full"
          style={{
            background:
              "conic-gradient(from 0deg, rgba(0,255,255,0.4), transparent 25%)",
          }}
          animate={{
            rotate: 360,
          }}
          transition={{
            duration: 8,
            repeat: Infinity,
            ease: "linear",
          }}
        />

        {[...Array(4)].map((_, i) => (
          <motion.div
            key={i}
            className="absolute inset-0 rounded-full border border-cyan-400/20"
            animate={{
              scale: [0.2, 1.5],
              opacity: [0.8, 0],
            }}
            transition={{
              duration: 5,
              delay: i * 1.2,
              repeat: Infinity,
              ease: "easeOut",
            }}
          />
        ))}
      </div>

    </div>
  );
}
