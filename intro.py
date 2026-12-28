
import streamlit as st
import streamlit.components.v1 as components
import json

def show_intro():

    js = r"""
    (() => {
        if (window.parent.__crIntro) return;
        window.parent.__crIntro = true;

        const doc = window.parent.document;

        const intro = doc.createElement("div");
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
            gap: 18px;
            padding: 20px;
            text-align: center;
            overflow: hidden;
            background: #0c0d12;
            font-family: Inter, sans-serif;
            transition: opacity .7s ease;
        }

        #cr-intro * {
            box-sizing: border-box;
        }

        #cr-intro .bg {
            position: absolute;
            inset: -15%;
            background:
                radial-gradient(circle at 24% 20%, rgba(0,209,176,.20), transparent 40%),
                radial-gradient(circle at 78% 72%, rgba(245,180,0,.16), transparent 42%),
                radial-gradient(circle at 58% 10%, rgba(95,225,205,.10), transparent 32%);
            filter: blur(40px);
            animation: cr-drift 24s ease-in-out infinite alternate;
        }

        @keyframes cr-drift {
            from { transform: translate(-3%,-2%) scale(1); }
            to { transform: translate(3%,3%) rotate(8deg) scale(1.12); }
        }

        #cr-intro canvas {
            position: relative;
            z-index: 1;
        }

        #cr-intro .globe {
            width: min(340px, 75vw, 38vh);
            aspect-ratio: 1;
        }

        #cr-intro .title {
            position: relative;
            z-index: 2;
            color: #F4F7FB;
            font-size: clamp(1.6rem, 5.6vw, 3.4rem);
            font-weight: 800;
            letter-spacing: .02em;
            line-height: 1.05;
            text-transform: uppercase;
        }

        #cr-intro .title em {
            color: #F5B400;
            font-style: italic;
        }

        #cr-intro .subtitle {
            position: relative;
            z-index: 2;
            color: #9fb0c8;
            font-size: .95rem;
            max-width: 34rem;
        }

        #cr-intro .ticker {
            position: relative;
            z-index: 2;
            width: min(640px, 90vw);
            overflow: hidden;
            white-space: nowrap;
        }

        #cr-intro .ticker span {
            display: inline-block;
            padding: 0 15px;
            color: #5fe1cd;
            font-size: .72rem;
            letter-spacing: .15em;
            animation: cr-ticker 18s linear infinite;
        }

        @keyframes cr-ticker {
            from { transform: translateX(100%); }
            to { transform: translateX(-100%); }
        }

        #cr-intro .bar {
            position: relative;
            z-index: 2;
            width: min(420px, 80vw);
            height: 2px;
            background: #262a36;
            margin-top: 8px;
        }

        #cr-intro .bar-fill {
            height: 100%;
            width: 0%;
            background: linear-gradient(90deg,#00A88F,#F5B400);
            transition: width .1s linear;
        }

        #cr-intro .status {
            position: relative;
            z-index: 2;
            color: #6b7689;
            font-size: .75rem;
            letter-spacing: .08em;
            text-transform: uppercase;
            min-height: 18px;
        }

        #cr-intro .enter {
            position: relative;
            z-index: 3;
            margin-top: 8px;
            padding: 9px 22px;
            background: transparent;
            color: #5FE1CD;
            border: 1px solid rgba(95,225,205,.5);
            border-radius: 5px;
            font-size: 11px;
            font-weight: 600;
            letter-spacing: 1.5px;
            cursor: pointer;
            transition: all .25s ease;
        }

        #cr-intro .enter:hover {
            background: rgba(95,225,205,.10);
            border-color: #5FE1CD;
        }

        @media (prefers-reduced-motion: reduce) {
            #cr-intro .bg,
            #cr-intro .ticker span {
                animation: none;
            }
        }
        </style>

        <div class="bg"></div>

        <canvas class="globe" width="680" height="680"></canvas>

        <div class="title">
            Credit Risk <em>Dashboard</em>
        </div>

        <div class="subtitle">
            Default prediction, model comparison and loan acceptance strategy, in one place.
        </div>

        <div class="ticker">
            <span>DATA ANALYSIS</span>
            <span>MODEL COMPARISON</span>
            <span>ACCEPTANCE STRATEGY</span>
            <span>LOAN SCORING</span>
            <span>PORTFOLIO ANALYTICS</span>
        </div>

        <div class="bar">
            <div class="bar-fill"></div>
        </div>

        <div class="status">Preparing your dashboard...</div>

        <button class="enter" type="button">ENTER →</button>
        `;

        doc.body.appendChild(intro);

        // Animated globe
        const canvas = intro.querySelector(".globe");
        const ctx = canvas.getContext("2d");

        const center = 340;
        const radius = 190;
        const points = [];

        // Generate points over a sphere
        for (let lat = -80; lat <= 80; lat += 5) {
            for (let lon = -180; lon <= 180; lon += 5) {
                points.push([lon, lat]);
            }
        }

        let animationFrame;

        function drawGlobe(time) {
            if (!intro.isConnected) {
                cancelAnimationFrame(animationFrame);
                return;
            }

            ctx.clearRect(0, 0, 680, 680);

            const rotation = time * 0.00015;

            const glow = ctx.createRadialGradient(
                center, center, radius * .6,
                center, center, radius * 1.3
            );

            glow.addColorStop(0, "rgba(0,168,143,.25)");
            glow.addColorStop(1, "rgba(0,168,143,0)");

            ctx.fillStyle = glow;
            ctx.beginPath();
            ctx.arc(center, center, radius * 1.3, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = "#0B2545";
            ctx.beginPath();
            ctx.arc(center, center, radius, 0, Math.PI * 2);
            ctx.fill();

            points.forEach(([lon, lat]) => {
                const longitude = (lon * Math.PI / 180) + rotation;
                const latitude = lat * Math.PI / 180;

                const x = Math.cos(latitude) * Math.sin(longitude);
                const y = Math.sin(latitude);
                const z = Math.cos(latitude) * Math.cos(longitude);

                if (z > 0) {
                    const px = center + radius * x;
                    const py = center - radius * y;

                    ctx.fillStyle = `rgba(95,225,205,${.25 + .75*z})`;
                    ctx.beginPath();
                    ctx.arc(px, py, 1.2 + 1.4*z, 0, Math.PI * 2);
                    ctx.fill();
                }
            });

            // Orbital rings
            const orbitColors = ["#5fe1cd", "#00A88F", "#F5B400"];

            orbitColors.forEach((color, i) => {
                const angle = rotation * (i + 1);
                const orbitRadius = 225 + i * 25;

                ctx.strokeStyle = color;
                ctx.globalAlpha = .35;
                ctx.lineWidth = 1.5;
                ctx.beginPath();
                ctx.arc(center, center, orbitRadius, 0, Math.PI * 2);
                ctx.stroke();

                ctx.globalAlpha = 1;
                ctx.fillStyle = color;
                ctx.shadowColor = color;
                ctx.shadowBlur = 15;
                ctx.beginPath();
                ctx.arc(
                    center + orbitRadius * Math.cos(angle),
                    center + orbitRadius * Math.sin(angle),
                    5, 0, Math.PI * 2
                );
                ctx.fill();
                ctx.shadowBlur = 0;
            });

            animationFrame = requestAnimationFrame(drawGlobe);
        }

        animationFrame = requestAnimationFrame(drawGlobe);

        // Loading animation
        const bar = intro.querySelector(".bar-fill");
        const status = intro.querySelector(".status");
        const enter = intro.querySelector(".enter");

        const messages = [
            "Loading loan data",
            "Preparing the risk models",
            "Building the acceptance strategy",
            "Your dashboard is ready"
        ];

        let progress = 0;
        let timer = null;

        function updateProgress() {
            progress += 1;
            bar.style.width = progress + "%";

            const index = Math.min(
                3,
                Math.floor(progress / 25)
            );

            status.textContent = messages[index];

            if (progress >= 100) {
                clearInterval(timer);
                status.textContent = "Your dashboard is ready";
            }
        }

        timer = setInterval(updateProgress, 80);

        // Close intro when ENTER is clicked
        function closeIntro() {
            clearInterval(timer);
            cancelAnimationFrame(animationFrame);

            intro.style.opacity = "0";

            setTimeout(() => {
                intro.remove();
                window.parent.__crIntro = false;
            }, 700);
        }

        enter.addEventListener("click", closeIntro);

    })();
    """

    components.html(
        f"""
        <script>
        const script = window.parent.document.createElement("script");
        script.textContent = {json.dumps(js)};
        window.parent.document.body.appendChild(script);
        </script>
        """,
        height=0,
        scrolling=False
    )
