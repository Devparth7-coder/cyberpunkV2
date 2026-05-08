const fullNumber = new Intl.NumberFormat("en-US");
const compactNumber = new Intl.NumberFormat("en-US", {
    notation: "compact",
    maximumFractionDigits: 1,
});


export function formatNumber(value) {
    return fullNumber.format(value);
}


export function formatCompact(value) {
    return compactNumber.format(value);
}


export async function fetchJson(url, fallback) {
    try {
        const response = await fetch(url);
        if (!response.ok) {
            throw new Error(`Request failed: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.warn(`Using fallback for ${url}`, error);
        return fallback;
    }
}


export function openLiveSocket(onMessage) {
    if (!window.location.protocol.startsWith("http")) {
        return null;
    }

    const isLocalHost = ["localhost", "127.0.0.1"].includes(window.location.hostname);
    if (!isLocalHost) {
        return null;
    }

    const protocol = window.location.protocol === "https:" ? "wss" : "ws";
    const socket = new WebSocket(`${protocol}://${window.location.host}/ws/live`);
    socket.addEventListener("message", (event) => {
        try {
            onMessage(JSON.parse(event.data));
        } catch (error) {
            console.warn("Invalid websocket payload", error);
        }
    });
    socket.addEventListener("error", () => socket.close());
    return socket;
}


export function initMatrixCanvas(canvasId = "matrix-canvas") {
    const canvas = document.getElementById(canvasId);
    if (!canvas) {
        return;
    }

    const context = canvas.getContext("2d");
    if (!context) {
        return;
    }

    let animationFrame = 0;
    let width = 0;
    let height = 0;
    const particles = [];
    const baseCount = 72;

    const setSize = () => {
        const ratio = window.devicePixelRatio || 1;
        width = window.innerWidth;
        height = window.innerHeight;
        canvas.width = Math.floor(width * ratio);
        canvas.height = Math.floor(height * ratio);
        canvas.style.width = `${width}px`;
        canvas.style.height = `${height}px`;
        context.setTransform(ratio, 0, 0, ratio, 0, 0);

        particles.length = 0;
        const count = Math.max(36, Math.floor((width / 1440) * baseCount));
        for (let index = 0; index < count; index += 1) {
            particles.push({
                x: Math.random() * width,
                y: Math.random() * height,
                vx: (Math.random() - 0.5) * 0.22,
                vy: (Math.random() - 0.5) * 0.22,
                radius: Math.random() * 2.4 + 0.6,
            });
        }
    };

    const draw = () => {
        context.clearRect(0, 0, width, height);
        context.fillStyle = "rgba(4, 5, 11, 0.18)";
        context.fillRect(0, 0, width, height);

        for (let i = 0; i < particles.length; i += 1) {
            const point = particles[i];
            point.x += point.vx;
            point.y += point.vy;

            if (point.x < -30) point.x = width + 30;
            if (point.x > width + 30) point.x = -30;
            if (point.y < -30) point.y = height + 30;
            if (point.y > height + 30) point.y = -30;

            for (let j = i + 1; j < particles.length; j += 1) {
                const peer = particles[j];
                const dx = point.x - peer.x;
                const dy = point.y - peer.y;
                const distance = Math.hypot(dx, dy);
                if (distance < 140) {
                    context.strokeStyle = `rgba(99, 241, 255, ${0.15 - distance / 1200})`;
                    context.lineWidth = 1;
                    context.beginPath();
                    context.moveTo(point.x, point.y);
                    context.lineTo(peer.x, peer.y);
                    context.stroke();
                }
            }

            const gradient = context.createRadialGradient(point.x, point.y, 0, point.x, point.y, point.radius * 6);
            gradient.addColorStop(0, "rgba(99, 241, 255, 0.95)");
            gradient.addColorStop(0.5, "rgba(141, 91, 255, 0.35)");
            gradient.addColorStop(1, "rgba(4, 5, 11, 0)");
            context.fillStyle = gradient;
            context.beginPath();
            context.arc(point.x, point.y, point.radius * 4, 0, Math.PI * 2);
            context.fill();
        }

        animationFrame = window.requestAnimationFrame(draw);
    };

    setSize();
    draw();
    window.addEventListener("resize", setSize);

    return () => {
        window.cancelAnimationFrame(animationFrame);
        window.removeEventListener("resize", setSize);
    };
}
