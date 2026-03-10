let activeDomain = "unknown";

// Track active tab
chrome.tabs.onActivated.addListener(async (info) => {
  try {
    const tab = await chrome.tabs.get(info.tabId);
    if (tab.url) {
      const url = new URL(tab.url);
      activeDomain = url.hostname;
    }
  } catch {
    activeDomain = "unknown";
  }
});

// Send activity every 5 seconds (testing)
setInterval(() => {
  chrome.idle.queryState(60, (state) => {
    const data = {
      domain: activeDomain,
      activityState: state,
      timestamp: Date.now()
    };

    fetch("https://focus-guard-producti-op7r.bolt.host/api/activity", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    })
    .then(() => console.log(" Activity sent:", data))
    .catch(err => console.error(" Send failed", err));
  });
}, 5000);
