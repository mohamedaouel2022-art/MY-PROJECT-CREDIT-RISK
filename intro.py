
import base64
import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


def _ambient():
    audio_file = Path(__file__).parent / "ambient.mp3"

    if audio_file.exists():
        encoded = base64.b64encode(
            audio_file.read_bytes()
        ).decode("utf-8")

        return f"data:audio/mpeg;base64,{encoded}"

    return ""


def show_intro():

    if st.session_state.get("_intro_shown", False):
        return

    st.session_state["_intro_shown"] = True

    ambient = _ambient()

    js = r"""
    (() => {

      const parentDoc = window.parent.document;

      if (parentDoc.getElementById("cr-intro")) return;

      const intro = parentDoc.createElement("div");
      intro.id = "cr-intro";

      intro.innerHTML = `
      <style>
        #cr-intro {
          position: fixed;
          inset: 0;
          z-index: 2147483647;
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
          gap: 20px;
          padding: 20px;
          overflow: hidden;
          background: #0c0d12;
          font-family: Inter, sans-serif;
          text-align: center;
          color: #F4F7FB;
          transition: opacity .7s ease;
        }

        #cr-intro canvas {
          position: relative;
        }

        #cr-intro .globe {
          width: min(340px, 75vw, 38vh);
          aspect-ratio: 1;
        }

        #cr-intro .title {
          font-size: clamp(28px, 5vw, 52px);
          font-weight: 800;
          letter-spacing: 1px;
        }

        #cr-intro .title em {
          color: #F5B400;
          font-style: italic;
        }

        #cr-intro .subtitle {
          color: #9fb0c8;
          font-size: 14px;
          max-width: 520px;
        }

        #cr-intro .ticker {
          color: #5fe1cd;
          font-size: 11px;
          letter-spacing: 3px;
          overflow: hidden;
        }

        #cr-intro .bar {
          width: min(480px, 80vw);
          height: 3px;
          background: #262a36;
        }

        #cr-intro .progress {
          height: 100%;
          width: 0;
          background: linear-gradient(
            90deg, #00A88F, #F5B400
          );
        }

        #cr-intro .message {
          color: #9fb0c8;
          font-size: 12px;
        }

        #cr-intro .robot {
          position: fixed;
          left: 25px;
          top: 35px;
          cursor: pointer;
          font-size: 30px;
          background: none;
          border: none;
          color: white;
        }

        @media (prefers-reduced-motion: reduce) {
          #cr-intro * {
            animation: none !important;
          }
        }
      </style>

      <canvas class="globe" width="680" height="680"></canvas>

      <div class="title">
        CREDIT RISK <em>DASHBOARD</em>
      </div>

      <div class="subtitle">
        Default prediction, model comparison and
        loan acceptance strategy, in one place.
      </div>

      <div class="ticker">
        DATA ANALYSIS · MODEL COMPARISON ·
        LOAN SCORING · PORTFOLIO ANALYTICS · AI CHATBOT
      </div>

      <div class="bar">
        <div class="progress"></div>
      </div>

      <div class="message">
        Preparing your dashboard...
      </div>

      <button class="robot" aria-label="Open sidebar">
        🤖
      </button>
      `;

      parentDoc.body.appendChild(intro);

      const canvas = intro.querySelector(".globe");
      const ctx = canvas.getContext("2d");

      const progress = intro.querySelector(".progress");
      const message = intro.querySelector(".message");

      const reducedMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
      ).matches;

      const center = 340;
      const radius = 190;

      let animationFrame = null;
      let timer = null;
      let start = performance.now();
      let finished = false;

      // Generate a dotted rotating globe.
      const points = [];

      for (let lat = -80; lat <= 80; lat += 5) {
        for (let lon = -180; lon <= 180; lon += 5) {
          const p = lat * Math.PI / 180;
          const l = lon * Math.PI / 180;

          points.push({
            x: Math.cos(p) * Math.sin(l),
            y: Math.sin(p),
            z: Math.cos(p) * Math.cos(l)
          });
        }
      }

      function draw(time) {

        if (finished || !intro.isConnected) return;

        ctx.clearRect(0, 0, 680, 680);

        const rotation = reducedMotion
          ? 0
          : time / 5000;

        const glow = ctx.createRadialGradient(
          center, center, 100,
          center, center, 260
        );

        glow.addColorStop(0, "rgba(0,168,143,.25)");
        glow.addColorStop(1, "rgba(0,168,143,0)");

        ctx.fillStyle = glow;
        ctx.beginPath();
        ctx.arc(center, center, 260, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = "#0B2545";
        ctx.beginPath();
        ctx.arc(center, center, radius, 0, Math.PI * 2);
        ctx.fill();

        for (const point of points) {

          const x =
            point.x * Math.cos(rotation) -
            point.z * Math.sin(rotation);

          const z =
            point.x * Math.sin(rotation) +
            point.z * Math.cos(rotation);

          if (z <= 0) continue;

          const px = center + radius * x;
          const py = center - radius * point.y;

          ctx.fillStyle =
            `rgba(95,225,205,${0.25 + z * 0.75})`;

          ctx.beginPath();
          ctx.arc(
            px, py,
            1.2 + z * 1.5,
            0, Math.PI * 2
          );
          ctx.fill();
        }

        if (!reducedMotion) {
          animationFrame = requestAnimationFrame(draw);
        }
      }

      draw(0);

      // Optional ambient audio.
      const audioSource = "__AMBIENT__";
      const audio = audioSource
        ? new Audio(audioSource)
        : null;

      if (audio) {
        audio.volume = 0.25;
        audio.loop = false;

        audio.play().catch(() => {
          // Browser autoplay restrictions are normal.
        });
      }

      // Progress and automatic transition.
      const duration = 7000;

      const steps = [
        "Loading loan data...",
        "Preparing the risk models...",
        "Building the acceptance strategy...",
        "Your dashboard is ready."
      ];

      function closeIntro() {

        if (finished) return;

        finished = true;

        if (timer) clearInterval(timer);

        if (animationFrame !== null) {
          cancelAnimationFrame(animationFrame);
        }

        if (audio) {
          audio.pause();
          audio.currentTime = 0;
        }

        intro.style.opacity = "0";

        setTimeout(() => {
          intro.remove();
        }, 750);
      }

      timer = setInterval(() => {

        const elapsed = performance.now() - start;

        const percentage = Math.min(
          elapsed / duration, 1
        );

        progress.style.width =
          (percentage * 100) + "%";

        message.textContent =
          steps[Math.min(
            3, Math.floor(percentage * 4)
          )];

        if (percentage >= 1) {
          closeIntro();
        }

      }, 50);

      // Robot opens the Streamlit sidebar.
      intro.querySelector(".robot").onclick = () => {

        const button = parentDoc.querySelector(
          '[data-testid="stExpandSidebarButton"]'
        );

        if (button) button.click();
      };

    })();
    """

    js = js.replace(
        "__AMBIENT__",
        json.dumps(ambient)[1:-1]
    )

    html = (
        "<script>"
        "const script = parent.document.createElement('script');"
        "script.textContent = "
        + json.dumps(js).replace("</", "<\\/")
        + ";"
        "parent.document.body.appendChild(script);"
        "</script>"
    )

    components.html(html, height=1)
