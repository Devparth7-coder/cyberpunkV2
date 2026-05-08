import { fetchJson, formatNumber, initMatrixCanvas, openLiveSocket } from "./shared.js";


const fallbackOverview = {
    player_name: "CipherRift",
    level: 28,
    xp: 19240,
    rank: "Diamond // Sector 7",
    faction: "AI Rebels",
    credits: 74250,
    rare_tokens: 19,
    queue_wait_seconds: 18,
    missions: [
        {
            title: "Zero-Day Extraction",
            mission_type: "coding",
            reward: "+650 XP / 2400 Credits",
            difficulty: "hard",
            eta_minutes: 18,
        },
        {
            title: "Arena Reflex Trial",
            mission_type: "gaming",
            reward: "+480 XP / Rare Token",
            difficulty: "medium",
            eta_minutes: 9,
        },
    ],
    recent_matches: [
        {
            mode: "1v1 Speed Coding",
            result: "Victory",
            score: "3 / 3 test suites cleared",
            reward_xp: 420,
            timestamp: "03m ago",
        },
    ],
    online_friends: ["NovaHex", "PulseZero", "AetherByte"],
    notifications: [
        {
            title: "Faction war window opened",
            detail: "Hackers and Guardians are contesting Sector-7 for the next 42 minutes.",
            priority: "critical",
        },
    ],
    ai_messages: [
        {
            agent: "Agent Nova",
            tone: "strategic",
            message: "Spectator counts are rising. Queue pressure suggests a tournament spike.",
        },
    ],
    leaderboard: [
        { rank: 1, handle: "NovaHex", score: 19840, specialty: "Algorithm Blitz" },
        { rank: 2, handle: "CipherRift", score: 19320, specialty: "Faction Warfare" },
    ],
};


function renderStack(id, items, factory) {
    const target = document.getElementById(id);
    if (!target) {
        return;
    }
    target.innerHTML = items.map(factory).join("");
}


function renderOverview(overview) {
    const map = {
        "dashboard-name": overview.player_name,
        "dashboard-level": formatNumber(overview.level),
        "dashboard-xp": formatNumber(overview.xp),
        "dashboard-rank": overview.rank,
        "dashboard-faction": overview.faction,
        "dashboard-credits": formatNumber(overview.credits),
        "dashboard-tokens": formatNumber(overview.rare_tokens),
        "dashboard-queue": `${overview.queue_wait_seconds}s`,
    };

    Object.entries(map).forEach(([id, value]) => {
        const element = document.getElementById(id);
        if (element) {
            element.textContent = value;
        }
    });

    renderStack(
        "mission-grid",
        overview.missions,
        (mission) => `
            <article class="mission-card priority-${mission.difficulty === "elite" ? "critical" : mission.difficulty === "hard" ? "high" : "medium"}">
                <header>
                    <strong>${mission.title}</strong>
                    <small>${mission.difficulty}</small>
                </header>
                <p>${mission.mission_type} mission //</p>
                <small>${mission.reward} // ${mission.eta_minutes} min</small>
            </article>
        `
    );

    renderStack(
        "recent-matches",
        overview.recent_matches,
        (match) => `
            <article class="stack-item">
                <header>
                    <strong>${match.mode}</strong>
                    <small>${match.timestamp}</small>
                </header>
                <p>${match.result} // ${match.score}</p>
                <small>Reward ${match.reward_xp} XP</small>
            </article>
        `
    );

    renderStack(
        "ai-messages",
        overview.ai_messages,
        (message) => `
            <article class="stack-item">
                <header>
                    <strong>${message.agent}</strong>
                    <small>${message.tone}</small>
                </header>
                <p>${message.message}</p>
            </article>
        `
    );

    renderStack(
        "dashboard-alerts",
        overview.notifications,
        (notice) => `
            <article class="stack-item priority-${notice.priority}">
                <header>
                    <strong>${notice.title}</strong>
                    <small>${notice.priority}</small>
                </header>
                <p>${notice.detail}</p>
            </article>
        `
    );

    renderStack(
        "dashboard-leaderboard",
        overview.leaderboard,
        (entry) => `
            <article class="stack-item">
                <header>
                    <strong>#${entry.rank} ${entry.handle}</strong>
                    <small>${formatNumber(entry.score)}</small>
                </header>
                <p>${entry.specialty}</p>
            </article>
        `
    );

    const friendCloud = document.getElementById("online-friends");
    if (friendCloud) {
        friendCloud.innerHTML = overview.online_friends
            .map((friend) => `<span class="friend-chip">${friend}</span>`)
            .join("");
    }
}


function startClock() {
    const clock = document.getElementById("dashboard-clock");
    if (!clock) {
        return;
    }

    const update = () => {
        clock.textContent = new Date().toLocaleTimeString("en-US", {
            hour: "2-digit",
            minute: "2-digit",
            second: "2-digit",
        });
    };

    update();
    window.setInterval(update, 1000);
}


async function hydrateDashboard() {
    const overview = await fetchJson("/api/dashboard/overview", fallbackOverview);
    renderOverview(overview);

    const updateSummaryFromStatus = async () => {
        const status = await fetchJson("/api/live/status", null);
        if (!status) {
            return;
        }

        const summary = document.getElementById("dashboard-summary");
        if (summary) {
            summary.textContent = `${overview.player_name} is tracking ${formatNumber(status.online_players)} live operators while ${formatNumber(status.active_matches)} matches unfold across the Nexus.`;
        }
    };

    const socket = openLiveSocket((payload) => {
        if (!payload?.status) {
            return;
        }

        const summary = document.getElementById("dashboard-summary");
        if (summary) {
            summary.textContent = `${overview.player_name} is tracking ${formatNumber(payload.status.online_players)} live operators while ${formatNumber(payload.status.active_matches)} matches unfold across the Nexus.`;
        }
    });

    if (!socket) {
        updateSummaryFromStatus();
        window.setInterval(updateSummaryFromStatus, 8000);
    }
}


initMatrixCanvas();
startClock();
hydrateDashboard();
