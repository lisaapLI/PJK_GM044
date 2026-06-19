export const formatTime = (seconds) => {
  const m = Math.floor(seconds / 60).toString().padStart(2,'0')
  const s = (seconds % 60).toString().padStart(2,'0')
  return `${m}:${s}`
}

// Light mode — saturated accent colors with white text where bg is dark/saturated
export const MATERI_COLORS = {
  'Limit':              { bg: 'bg-[#1565C0]',         text: 'text-white', border: 'border-black', hex: '#1565C0'  },
  'Turunan':            { bg: 'bg-secondary',          text: 'text-white', border: 'border-black', hex: '#8b5cf6'  },
  'Aplikasi Turunan':   { bg: 'bg-[#2E7D32]',         text: 'text-white', border: 'border-black', hex: '#2E7D32'  },
  'Integral Tentu':     { bg: 'bg-primary',            text: 'text-white', border: 'border-black', hex: '#00d9a3'  },
  'Teknik Integrasi':   { bg: 'bg-tertiary',           text: 'text-white', border: 'border-black', hex: '#f5a623'  },
  'Integral Lipat':     { bg: 'bg-error',              text: 'text-white', border: 'border-black', hex: '#ef4444'  },
}

export const KESULITAN_COLORS = {
  'Mudah':  { bg: 'bg-primary',   text: 'text-white', hex: '#00d9a3' },
  'Sedang': { bg: 'bg-tertiary',  text: 'text-white', hex: '#f5a623' },
  'Sulit':  { bg: 'bg-error',     text: 'text-white', hex: '#ef4444' },
}

export const MATERI_BAR_COLOR = {
  'Limit':            '#1565C0',
  'Turunan':          '#8b5cf6',
  'Aplikasi Turunan': '#2E7D32',
  'Integral Tentu':   '#00b386',
  'Teknik Integrasi': '#f5a623',
  'Integral Lipat':   '#ef4444',
}

export const KATEGORI_CONFIG = {
  Beginner:     { color: 'text-tertiary',  icon: '📚', desc: 'Terus semangat belajar Kalkulus!', accent: 'bg-tertiary' },
  Intermediate: { color: 'text-secondary', icon: '⚡', desc: 'Kamu sudah di jalur yang benar!',  accent: 'bg-secondary' },
  Advanced:     { color: 'text-primary',   icon: '🏆', desc: 'Luar biasa! Pertahankan!',         accent: 'bg-primary' },
}

export const TIPE_ICONS = {
  Video:   '▶',
  Artikel: '📄',
  Latihan: '✏️',
  Buku:    '📚',
}
