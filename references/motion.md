# Motion Reference (`motiondivision/motion`)

> Source: <https://github.com/motiondivision/motion> (MIT License)
>
> Use Motion for GPU-accelerated, 120fps animations in React, JavaScript, and Vue — springs, gestures, layout transitions, scroll-linked motion, and exit animations.

## Installation & Imports

```bash
# React or Vanilla JavaScript
npm install motion

# Vue
npm install motion-v
```

> **Important:** Framer Motion is now **Motion**. Always import from `motion/react` instead of `framer-motion` in React projects.

- React: `import { motion, AnimatePresence, useScroll, useTransform, useSpring } from "motion/react"`
- Vanilla JS: `import { animate, scroll, stagger, inView } from "motion"`
- Vue: `import { Motion } from "motion-v"`

## Core Principles (Anti-Slop Motion)

1. **Animate compositor properties only:** `transform` (`x`, `y`, `scale`, `rotate`), `opacity`, and `clipPath`. Avoid animating `width`, `height`, `top`, `left`, `margin`, or `padding` directly — use `layout` for geometry changes.
2. **Respect `prefers-reduced-motion`:** Wrap your React app in `<MotionConfig reducedMotion="user">` so all users sensitive to motion get instant/reduced transitions automatically.
3. **Prefer springs for interactive UI:** Springs feel physical and interruptible when users click rapidly. Keep UI transitions snappy (150–350ms or tight spring stiffness).
4. **Use `viewport={{ once: true, amount: "some" }}`:** Avoid elements staying invisible on short mobile viewports or re-animating noisily on every scroll up/down.
5. **Restraint over spectacle:** Animate one clear focal element per section. Never bounce everything on page load.

## Common React Patterns

### Entrance & Hover/Tap Micro-interactions

```tsx
import { motion } from "motion/react";

export function ActionCard({ children }: { children: React.ReactNode }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.28, ease: [0.22, 1, 0.36, 1] }}
      whileHover={{ y: -2 }}
      whileTap={{ scale: 0.98 }}
    >
      {children}
    </motion.div>
  );
}
```

### Exit Animations (`AnimatePresence`)

```tsx
import { AnimatePresence, motion } from "motion/react";

export function Toast({ open, message }: { open: boolean; message: string }) {
  return (
    <AnimatePresence>
      {open && (
        <motion.div
          key="toast"
          initial={{ opacity: 0, y: 16, scale: 0.96 }}
          animate={{ opacity: 1, y: 0, scale: 1 }}
          exit={{ opacity: 0, y: 8, scale: 0.96 }}
          transition={{ duration: 0.18 }}
          role="status"
        >
          {message}
        </motion.div>
      )}
    </AnimatePresence>
  );
}
```

### Shared Layout Transitions (`layoutId`)

```tsx
{tabs.map((tab) => (
  <button key={tab.id} onClick={() => setActive(tab.id)} className="relative px-3 py-2">
    {active === tab.id && (
      <motion.span
        layoutId="active-tab-pill"
        className="absolute inset-0 rounded-full bg-zinc-900"
        transition={{ type: "spring", stiffness: 420, damping: 34 }}
      />
    )}
    <span className="relative z-10">{tab.label}</span>
  </button>
))}
```

### Scroll-Linked Progress

```tsx
import { motion, useScroll, useSpring } from "motion/react";

export function ScrollProgress() {
  const { scrollYProgress } = useScroll();
  const scaleX = useSpring(scrollYProgress, { stiffness: 300, damping: 35, restDelta: 0.001 });
  return <motion.div style={{ scaleX, transformOrigin: "0% 50%" }} className="fixed inset-x-0 top-0 h-0.5 bg-current" />;
}
```

### Vanilla JS (`motion`)

```js
import { animate, stagger, inView } from "motion";

inView(".feature-grid", () => {
  animate(
    ".feature-card",
    { opacity: [0, 1], y: [16, 0] },
    { duration: 0.4, delay: stagger(0.06), ease: [0.22, 1, 0.36, 1] }
  );
});
```

## Choosing Motion vs. Other Animation Tools

| Need | Use |
|---|---|
| React UI states, drawers, modals, tabs, layout FLIP, gestures | **Motion** (`motion/react`) |
| Complex SVG morphing, multi-track timelines, lightweight vanilla JS | **Anime.js** (`references/anime.md`) |
| Designer-authored After Effects vector animations | **Lottie Web** (`references/lottie-web.md`) |
| Rendered MP4 product showcase or programmatic video | **Remotion** / **UI Video Showcase** |

## Official Links

- Docs: <https://motion.dev/docs>
- React quick start: <https://motion.dev/docs/react>
- JavaScript quick start: <https://motion.dev/docs/quick-start>
- Vue quick start: <https://motion.dev/docs/vue>
