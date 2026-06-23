export async function POST(request: Request) {
  const body = await request.json();

  const response = await fetch(
    "https://cyber-resilience-backend.onrender.com/api/simulate",
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(body),
    }
  );

  const data = await response.json();

  return Response.json(data);
}
