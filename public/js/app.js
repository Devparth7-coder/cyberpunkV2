import { fetchJson, formatCompact, formatNumber, initMatrixCanvas, openLiveSocket } from "./shared.js";


const fallbackStatus = {
    online_players: 12480,
    active_matches: 318,
    running_tournaments: 14,
    credits_circulating: 1845000,
    ai_agents_online: 128,
    signal: "Neural grid synchronized",
};

const fallbackOverview = {
    ai_messages: [
        {
            agent: "Agent Nova",
            tone: "strategic",
            message: "Spectator counts are rising. Queue pressure suggests a tournament spike.",
        },
        {
            agent: "Agent Kairo",
            tone: "hacker",
            message: "Your code execution tempo is ahead of the sector average by 12 percent.",
        },
        {
            agent: "Agent Solace",
            tone: "mentor",
            message: "A hidden mission is close. Chain one more win to unlock it.",
        },
    ],
};

const fallbackFeed = [
    {
        actor: "NovaHex",
        event: "won a ranked clash inside",
        target: "The Neon Arena",
        channel: "arena",
        timestamp: "19:42 UTC",
        intensity: "critical",
    },
    {
        actor: "PulseZero",
        event: "triggered an elite mission across",
        target: "Ghost Grid",
        channel: "missions",
        timestamp: "19:39 UTC",
        intensity: "elevated",
    },
    {
        actor: "GlitchSaint",
        event: "secured a faction uplink near",
        target: "Sector-7",
        channel: "factions",
        timestamp: "19:36 UTC",
        intensity: "normal",
    },
];

const rotatorTerms = [
    "coding battles",
    "multiplayer factions",
    "AI mission chains",
    "neon esports",
    "social warfare",
];

let currentFeed = [...fallbackFeed];


function animateValue(element, nextValue, formatter) {
    if (!element) {
        return;
    }

    const currentValue = Number(element.dataset.value || 0);
    const start = Number.isFinite(currentValue) ? currentValue : 0;
    const duration = 900;
    const startedAt = performance.now();
    element.dataset.value = String(nextValue);

    const tick = (now) => {
        const progress = Math.min((now - startedAt) / duration, 1);
        const eased = 1 - (1 - progress) ** 3;
        const value = start + (nextValue - start) * eased;
        element.textContent = formatter(Math.round(value));
        if (progress < 1) {
            requestAnimationFrame(tick);
        }
    };

    requestAnimationFrame(tick);
}


function updateStatus(status) {
    animateValue(document.getElementById("players-online"), status.online_players, formatNumber);
    animateValue(document.getElementById("matches-live"), status.active_matches, formatNumber);
    animateValue(document.getElementById("ai-agents"), status.ai_agents_online, formatNumber);
    animateValue(document.getElementById("stats-players"), status.online_players, formatNumber);
    animateValue(document.getElementById("stats-tournaments"), status.running_tournaments, formatNumber);
    animateValue(document.getElementById("stats-credits"), status.credits_circulating, formatCompact);

    const creditFlow = document.getElementById("credit-flow");
    if (creditFlow) {
        creditFlow.textContent = formatCompact(status.credits_circulating);
    }

    const signal = document.getElementById("signal-status");
    if (signal) {
        signal.textContent = status.signal;
    }

    const signalStat = document.getElementById("stats-signal");
    if (signalStat) {
        signalStat.textContent = status.signal.replace("AI mission engine", "Mission engine");
    }
}


function renderAgents(messages) {
    const agentGrid = document.getElementById("agent-grid");
    if (!agentGrid) {
        return;
    }

    agentGrid.innerHTML = messages
        .map(
            (entry) => `
                <article class="agent-card">
                    <header>
                        <strong>${entry.agent}</strong>
                        <small>${entry.tone}</small>
                    </header>
                    <p>${entry.message}</p>
                </article>
            `
        )
        .join("");
}


function renderFeed(items) {
    const eventFeed = document.getElementById("event-feed");
    if (!eventFeed) {
        return;
    }

    eventFeed.innerHTML = items
        .map(
            (item) => `
                <article class="feed-item priority-${item.intensity}">
                    <header>
                        <strong>${item.actor}</strong>
                        <small class="channel-${item.channel}">${item.channel}</small>
                    </header>
                    <p>${item.event} <span class="gradient-text">${item.target}</span></p>
                    <small>${item.timestamp}</small>
                </article>
            `
        )
        .join("");
}


function renderTicker(items) {
    const ticker = document.getElementById("live-ticker");
    if (!ticker) {
        return;
    }

    ticker.innerHTML = items
        .map(
            (item) => `
                <span class="ticker-pill channel-${item.channel}">
                    <strong>${item.actor}</strong>
                    <span>${item.event} ${item.target}</span>
                </span>
            `
        )
        .join("");
}


function startRotator() {
    const target = document.getElementById("hero-rotator");
    if (!target) {
        return;
    }

    let index = 0;
    window.setInterval(() => {
        index = (index + 1) % rotatorTerms.length;
        target.textContent = rotatorTerms[index];
    }, 2400);
}


async function hydrateLanding() {
    const loadLiveData = async () => {
        const [status, overview, feed] = await Promise.all([
            fetchJson("/api/live/status", fallbackStatus),
            fetchJson("/api/dashboard/overview", fallbackOverview),
            fetchJson("/api/live/feed?limit=6", fallbackFeed),
        ]);

        currentFeed = [...feed];
        updateStatus(status);
        renderAgents(overview.ai_messages || fallbackOverview.ai_messages);
        renderFeed(feed);
        renderTicker(feed);

        const missionBlurb = document.getElementById("mission-blurb");
        if (missionBlurb && overview.ai_messages?.length) {
            missionBlurb.textContent = overview.ai_messages[0].message;
        }
    };

    await loadLiveData();

    const socket = openLiveSocket((payload) => {
        if (!payload?.status || !payload?.activity) {
            return;
        }
        updateStatus(payload.status);
        currentFeed = [payload.activity, ...currentFeed].slice(0, 6);
        renderFeed(currentFeed);
        renderTicker(currentFeed);
    });

    if (!socket) {
        window.setInterval(loadLiveData, 8000);
    }
}


initMatrixCanvas();
startRotator();
hydrateLanding();
