# Lottie Web Reference (`airbnb/lottie-web`)

> Source: <https://github.com/airbnb/lottie-web> (MIT License)
>
> Use Lottie Web to render Adobe After Effects animations exported as JSON (via Bodymovin) natively in the browser with crisp vector quality and full playback control.

## Installation

```bash
npm install lottie-web
```

## Basic Usage (Vanilla JS / TypeScript)

```ts
import lottie, { type AnimationItem } from "lottie-web";

const anim: AnimationItem = lottie.loadAnimation({
  container: document.getElementById("hero-lottie")!,
  renderer: "svg", // "svg" | "canvas" | "html"
  loop: true,
  autoplay: true,
  path: "/animations/hero.json", // or pass `animationData` directly
});

// Cleanup on unmount
anim.destroy();
```

## React Wrapper Pattern (with Cleanup & Reduced Motion)

```tsx
import { useEffect, useRef } from "react";
import lottie, { type AnimationItem } from "lottie-web";

interface LottiePlayerProps {
  animationData: object;
  loop?: boolean;
  className?: string;
}

export function LottiePlayer({ animationData, loop = true, className }: LottiePlayerProps) {
  const containerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const el = containerRef.current;
    if (!el) return;

    const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const anim: AnimationItem = lottie.loadAnimation({
      container: el,
      renderer: "svg",
      loop: prefersReduced ? false : loop,
      autoplay: !prefersReduced,
      animationData,
      rendererSettings: {
        preserveAspectRatio: "xMidYMid slice",
        progressiveLoad: true,
      },
    });

    if (prefersReduced) {
      // Show a clean settled frame instead of looping motion
      anim.goToAndStop(0, true);
    }

    return () => {
      anim.destroy();
    };
  }, [animationData, loop]);

  return <div ref={containerRef} className={className} aria-hidden="true" />;
}
```

## Choosing a Renderer

| Renderer | Best For | Trade-off |
|---|---|---|
| `svg` (default) | Icons, logos, crisp vector illustrations at any DPI | Slower with hundreds of complex masks/paths |
| `canvas` | Heavy particle/vector scenes, mobile performance | Fixed pixel resolution (watch `devicePixelRatio`) |
| `html` | Simple layer transforms with DOM integration | Limited After Effects feature support |

## Useful Playback Controls

- `anim.play()` / `anim.pause()` / `anim.stop()`
- `anim.setSpeed(1.5)` — playback multiplier (`-1` reverses)
- `anim.setDirection(-1)` — forward (`1`) or reverse (`-1`)
- `anim.goToAndPlay(frame, true)` / `anim.goToAndStop(frame, true)`
- `anim.playSegments([10, 45], true)` — play a specific frame segment (great for hover/click states)
- `anim.destroy()` — **always call on unmount** to prevent memory leaks and zombie RAF loops

## Production Best Practices

1. **Lazy-load large JSON files** (`import()` or `path`) so animations do not block LCP/FCP.
2. **Use `lottie_light.min.js`** if your animation does not use After Effects expressions — it dramatically reduces bundle size.
3. **Mark decorative animations `aria-hidden="true"`**, or provide a clear accessible label if the animation conveys meaning.
4. **Pause off-screen animations** using `IntersectionObserver` to keep CPU/battery usage low.
5. **Respect `prefers-reduced-motion`** by stopping on a meaningful resting frame.

## Official Links

- Repository: <https://github.com/airbnb/lottie-web>
- Documentation: <https://airbnb.io/lottie/>
