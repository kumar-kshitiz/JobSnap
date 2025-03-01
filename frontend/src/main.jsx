import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
// import './index.css'
import App from './App.jsx'
// import All_features from './All_features.jsx'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <App/>
    {/* <All_features/> */}
  </StrictMode>,
)
