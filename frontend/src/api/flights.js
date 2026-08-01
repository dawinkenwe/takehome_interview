const API_BASE_URL = "/api";


export async function searchFlights({
  origin,
  destination,
  date,
}) {

  const params = new URLSearchParams({
    origin,
    destination,
    date,
  });


  const response = await fetch(
    `${API_BASE_URL}/search?${params}`
  );


  if (!response.ok) {
    const error = await response.json();

    throw new Error(
      error.detail || "Flight search failed"
    );
  }


  return response.json();
}