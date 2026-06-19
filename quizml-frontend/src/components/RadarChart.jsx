import {
  RadarChart as ReRadarChart, Radar, PolarGrid,
  PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer, Tooltip,
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Cell, LabelList
} from 'recharts'

const MATERI_COLOR = {
  'Limit':            '#b4ffec',
  'Turunan':          '#d0bfee',
  'Aplikasi Turunan': '#4CAF50',
  'Integral Tentu':   '#7fd6c3',
  'Teknik Integrasi': '#f6d06e',
  'Integral Lipat':   '#ffb4ab',
}

const SHORT_LABEL = {
  'Limit':            'LIMIT',
  'Turunan':          'TURUNAN',
  'Aplikasi Turunan': 'APP.TRN',
  'Integral Tentu':   'INT.TNT',
  'Teknik Integrasi': 'TEK.INT',
  'Integral Lipat':   'INT.LPT',
}

// ── Level Chart: Bar Chart (lebih cocok untuk 2 materi) ──
export function LevelRadarChart({ scores, level }) {
  const data = Object.entries(scores).map(([materi, skor]) => ({
    materi:     SHORT_LABEL[materi] || materi,
    fullMateri: materi,
    skor:       Math.round(skor),
    color:      MATERI_COLOR[materi] || '#b4ffec',
  }))

  const CustomLabel = ({ x, y, width, value }) => (
    <text x={x + width / 2} y={y - 8} fill="#e5e2e1"
      textAnchor="middle" fontSize={14} fontFamily="JetBrains Mono" fontWeight="bold">
      {value}%
    </text>
  )

  return (
    <ResponsiveContainer width="100%" height={240}>
      <BarChart data={data} margin={{ top: 30, right: 20, bottom: 10, left: 0 }}
        barCategoryGap="30%">
        <CartesianGrid strokeDasharray="3 3" stroke="#3e4946" vertical={false} />
        <XAxis
          dataKey="materi"
          tick={{ fill: '#bdc9c5', fontSize: 12, fontFamily: 'JetBrains Mono', fontWeight: 700 }}
          axisLine={{ stroke: '#3e4946' }}
          tickLine={false}
        />
        <YAxis
          domain={[0, 100]}
          tick={{ fill: '#3e4946', fontSize: 9, fontFamily: 'JetBrains Mono' }}
          axisLine={false}
          tickLine={false}
          tickCount={5}
        />
        <Tooltip
          cursor={{ fill: 'rgba(255,255,255,0.05)' }}
          contentStyle={{
            background: '#201f1f',
            border: '2px solid #000',
            borderRadius: 0,
            color: '#e5e2e1',
            fontSize: 12,
            fontFamily: 'JetBrains Mono',
            boxShadow: '4px 4px 0px 0px rgba(0,0,0,1)',
          }}
          formatter={(v, n, p) => [`${v}%`, p.payload.fullMateri]}
          labelFormatter={() => ''}
        />
        <Bar dataKey="skor" radius={0} maxBarSize={80}>
          {data.map((entry, idx) => (
            <Cell key={idx} fill={entry.color} stroke="#000" strokeWidth={2} />
          ))}
          <LabelList dataKey="skor" content={<CustomLabel />} />
        </Bar>
      </BarChart>
    </ResponsiveContainer>
  )
}

// ── Dashboard Chart: Radar Chart (6 materi, polygon penuh) ──
export function DashboardRadarChart({ historyScores }) {
  const ALL_MATERI = [
    'Limit', 'Turunan', 'Aplikasi Turunan',
    'Integral Tentu', 'Teknik Integrasi', 'Integral Lipat'
  ]

  const data = ALL_MATERI.map(materi => ({
    materi:     SHORT_LABEL[materi] || materi,
    fullMateri: materi,
    skor:       Math.round(historyScores[materi] || 0),
    fullMark:   100,
  }))

  return (
    <ResponsiveContainer width="100%" height={300}>
      <ReRadarChart data={data} margin={{ top: 20, right: 30, bottom: 20, left: 30 }}>
        <PolarGrid stroke="#3e4946" strokeDasharray="2 2" />
        <PolarAngleAxis
          dataKey="materi"
          tick={{ fill: '#bdc9c5', fontSize: 10, fontFamily: 'JetBrains Mono', fontWeight: 600 }}
        />
        <PolarRadiusAxis
          angle={30} domain={[0, 100]}
          tick={{ fill: '#3e4946', fontSize: 9 }}
          axisLine={false}
        />
        <Radar
          name="Skor"
          dataKey="skor"
          stroke="#b4ffec"
          fill="#b4ffec"
          fillOpacity={0.3}
          strokeWidth={2}
        />
        <Tooltip
          contentStyle={{
            background: '#201f1f',
            border: '2px solid #000',
            borderRadius: 0,
            color: '#e5e2e1',
            fontSize: 12,
            fontFamily: 'JetBrains Mono',
            boxShadow: '4px 4px 0px 0px rgba(0,0,0,1)',
          }}
          formatter={(v, n, p) => [`${v}%`, p.payload.fullMateri]}
          labelFormatter={() => ''}
        />
      </ReRadarChart>
    </ResponsiveContainer>
  )
}

export default LevelRadarChart
