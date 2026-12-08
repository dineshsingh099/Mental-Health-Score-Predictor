const API_BASE = "https://mental-health-score-predictor-tp8x.onrender.com";

export async function predictMentalHealth(payload) {
	const res = await fetch(`${API_BASE}/predict`, {
		method: "POST",
		headers: { "Content-Type": "application/json" },
		body: JSON.stringify(payload),
	});
	return res;
}

export { API_BASE };
