// Illustration of the teacher view. The figures are made-up sample data and labelled as such.
const ROWS = [
  ['Student A', '86%', 'Paid', 'ok'],
  ['Student B', '74%', 'Due', 'due'],
  ['Student C', '91%', 'Paid', 'ok'],
  ['Student D', '68%', 'Due', 'due']
]

export default function ProductPreview() {
  return (
    <div className="preview" role="img" aria-label="Example of the ClassConnect teacher view showing attendance, test scores and fee status, with sample data">
      <div className="preview-bar">Class 10 · Morning batch<span className="preview-tag">Sample data</span></div>
      <div className="preview-stats">
        <div className="preview-stat"><b>28/32</b><span>Present today</span></div>
        <div className="preview-stat"><b>80%</b><span>Last test average</span></div>
        <div className="preview-stat"><b>6</b><span>Fees due</span></div>
      </div>
      <table>
        <thead><tr><th>Student</th><th>Last test</th><th>This month's fee</th></tr></thead>
        <tbody>
          {ROWS.map(([name, score, fee, tone]) => (
            <tr key={name}><td>{name}</td><td>{score}</td><td><span className={`pill ${tone}`}>{fee}</span></td></tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
