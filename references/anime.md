# Anime.js Reference (`juliangarnier/anime`)

> Source: <https://github.com/juliangarnier/anime> (MIT License)
>
> Use Anime.js for fast, lightweight, versatile animations across CSS, SVG, HTML, Canvas2D, WebGL, and WebGPU — especially great for orchestrated timelines, staggering grids, and SVG line/morph effects.

## Installation

```bash
npm install animejs
```

## Core Concepts (v4 / v5 Modern ESM API)

Anime.js exposes tree-shakable helpers:

- `animate(targets, params)` — animate CSS properties, transforms, SVG attributes, or JS object values
- `createTimeline(defaults)` — sequence and overlap multiple animations precisely
- `stagger(value, options)` — rhythmic delays or values across grids and lists
- `createSpring(params)` — physics-based spring easing
- `createScope()` — cleanly group and revert animations (essential in React `useEffect`)

## Common Patterns

### Simple Staggered Entrance

```js
import { animate, stagger } from "animejs";

animate(".grid-item", {
  opacity: [0, 1],
  y: [20, 0],
  delay: stagger(60, { from: "center" }),
  duration: 600,
  ease: "outExpo",
});
```

### Orchestrated Timeline

```js
import { createTimeline, stagger } from "animejs";

const tl = createTimeline({
  defaults: {
    duration: 500,
    ease: "outCubic",
  },
});

tl.add(".hero-kicker", { opacity: [0, 1], y: [10, 0] })
  .add(".hero-title", { opacity: [0, 1], y: [18, 0] }, "-=300")
  .add(".hero-cta", { opacity: [0, 1], scale: [0.96, 1] }, "-=250")
  .add(".hero-metric", { opacity: [0, 1], y: [12, 0], delay: stagger(80) }, "-=200");
```

### React Integration with Proper Cleanup (`createScope`)

```tsx
import { useEffect, useRef } from "react";
import { animate, createScope, stagger } from "animejs";

export function StaggerList() {
  const root = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!root.current) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

    const scope = createScope({ root }).add(() => {
      animate(".item", {
        opacity: [0, 1],
        y: [14, 0],
        delay: stagger(50),
        duration: 450,
        ease: "outQuart",
      });
    });

    return () => scope.revert();
  }, []);

  return (
    <div ref={root}>
      <div className="item">One</div>
      <div className="item">Two</div>
      <div className="item">Three</div>
    </div>
  );
}
```

### Animating Numeric Counters / JS Objects

```js
import { animate } from "animejs";

const state = { value: 0 };
const el = document.querySelector("#metric");

animate(state, {
  value: 1248,
  duration: 900,
  ease: "outExpo",
  onUpdate: () => {
    if (el) el.textContent = Math.round(state.value).toLocaleString();
  },
});
```

## Anti-Slop Guidelines

1. **Always check `prefers-reduced-motion`** before running autoplay timelines.
2. **Always revert scopes/instances on unmount** (`scope.revert()`) in SPAs/React.
3. **Prefer GPU-friendly transforms & opacity** over animating layout properties (`top`, `left`, `width`, `height`).
4. **Keep staggers tight** (`30–80ms` per item) and cap total sequence time so users are never waiting to read content.
5. **Version note:** Anime.js v4/v5 uses named ESM imports (`import { animate, stagger } from 'animejs'`), not the legacy v3 default export (`anime({...})`). Check `package.json` in the target project before choosing syntax.

## Official Links

- Repository: <https://github.com/juliangarnier/anime>
- Docs: <https://animejs.com/documentation/>
