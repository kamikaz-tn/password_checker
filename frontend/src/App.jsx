import { useEffect, useRef, useState } from 'react'

const API = 'http://localhost:8000'

export default function App() {
  const [password, setPassword] = useState('')
  const [show, setShow] = useState(false)
  const [result, setResult] = useState(null)
  const [history, setHistory] = useState([])
  const debounce = useRef(null)

  const loadHistory = async () => {
    try {
      const r = await fetch(`${API}/api/history`)
      if (r.ok) setHistory(await r.json())
    } catch {}
  }

  useEffect(() => { loadHistory() }, [])

  useEffect(() => {
    if (debounce.current) clearTimeout(debounce.current)
    if (!password) { setResult(null); return }
    debounce.current = setTimeout(async () => {
      try {
        const r = await fetch(`${API}/api/check`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ password })
        })
        if (r.ok) {
          setResult(await r.json())
          loadHistory()
        }
      } catch (e) {
        console.error(e)
      }
    }, 400)
  }, [password])

  const score = result?.score ?? 0
  const fillWidth = result ? ((score + 1) / 5) * 100 : 0

  return (
    <div className="container">
      <h1>🔐 Password Checker</h1>
      <p className="subtitle">Check your password strength in real time</p>

      <div className="card">
        <input
          type={show ? 'text' : 'password'}
          value={password}
          onChange={e => setPassword(e.target.value)}
          placeholder="Type a password…"
          autoFocus
        />
        <div className="row">
          <input
            id="show"
            type="checkbox"
            checked={show}
            onChange={e => setShow(e.target.checked)}
            style={{ width: 'auto' }}
          />
          <label htmlFor="show">Show password</label>
        </div>

        <div className="meter">
          <div
            className={`meter-fill score-${score}`}
            style={{ width: `${fillWidth}%` }}
          />
        </div>

        {result && (
          <>
            <div className="stats">
              <div className="stat">
                <div className="stat-value">{result.strength_label}</div>
                <div className="stat-label">Strength</div>
              </div>
              <div className="stat">
                <div className="stat-value">{result.entropy}</div>
                <div className="stat-label">Entropy (bits)</div>
              </div>
              <div className="stat">
                <div className="stat-value">{result.length}</div>
                <div className="stat-label">Length</div>
              </div>
            </div>
            <p style={{ marginTop: '1rem' }}>
              <strong>Crack time:</strong> {result.crack_time_display}
            </p>
            {result.feedback.length > 0 && (
              <ul className="warning">
                {result.feedback.map((f, i) => <li key={i}>{f}</li>)}
              </ul>
            )}
            {result.suggestions.length > 0 && (
              <ul className="tip">
                {result.suggestions.map((s, i) => <li key={i}>{s}</li>)}
              </ul>
            )}
          </>
        )}
      </div>

      {history.length > 0 && (
        <div className="card">
          <h3 style={{ marginTop: 0 }}>Recent checks</h3>
          {history.map(h => (
            <div key={h.id} className="history-item">
              <span>{h.strength_label}</span>
              <span>len {h.length} · {h.entropy} bits</span>
              <span style={{ color: '#64748b' }}>
                {new Date(h.created_at).toLocaleTimeString()}
              </span>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
