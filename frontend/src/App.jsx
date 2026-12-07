import { useState, useEffect } from 'react'

function App() {
  const [status, setStatus] = useState('Connecting...')

  useEffect(() => {
    const controller = new AbortController()

    // Request the health status from FastAPI
    fetch('http://127.0.0.1:8000/health', {
      signal: controller.signal
    })
      .then(response => {
        if (!response.ok) {
          throw new Error('Backend request failed')
        }

        return response.json()
      })
      .then(data => setStatus(data.status))
      .catch(error => {
        if (error.name !== 'AbortError') {
          setStatus('Connection failed')
        }
      })

    return () => controller.abort()
  }, [])

  return (
    <main>
      <h1>Mimir</h1>
      <p>Student Community Platform</p>
      <p>Backend status: {status}</p>
    </main>
  )
}

export default App