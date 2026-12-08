const API_BASE = "http://127.0.0.1:8000";

export async function predictMentalHealth(payload) {
	const res = await fetch(`${API_BASE}/predict`, {
		method: "POST",
		headers: { "Content-Type": "application/json" },
		body: JSON.stringify(payload),
	});
	return res;
}

export { API_BASE };
