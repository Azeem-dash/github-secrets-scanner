import type { NextApiRequest, NextApiResponse } from 'next';

export default async function handler(
  req: NextApiRequest,
  res: NextApiResponse
) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const { diff } = req.body;

  if (!diff) {
    return res.status(400).json({ error: 'Diff is required' });
  }

  try {
    // Call the Flask backend scanner API
    const backendUrl = process.env.FLASK_API_URL || 'http://localhost:8080';
    const response = await fetch(`${backendUrl}/api/scan`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ diff }),
    });

    if (!response.ok) {
      throw new Error('Backend scan failed');
    }

    const result = await response.json();
    return res.status(200).json(result);
  } catch (error) {
    console.error('Scan API error:', error);
    return res.status(500).json({ error: 'Scan failed' });
  }
}
