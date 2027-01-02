type Job = {
  job_id: string
  title: string
  company: string
}

const jobs: Job[] = [
  { job_id: '1', title: 'Software Developer Intern', company: 'Acme' },
  { job_id: '2', title: 'Backend Engineer Intern', company: 'Example Ltd' },
]

function App() {
  return (
    <main>
      <h1>pinged</h1>
      <p>{jobs.length} internships</p>

      <ul>
        {jobs.map((job) => (
          <li key={job.job_id}>
            {job.title} at {job.company}
          </li>
        ))}
      </ul>
    </main>
  )
}

export default App