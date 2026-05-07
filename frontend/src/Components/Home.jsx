import React from 'react'
import { Link } from 'react-router-dom';
import 'bootstrap/dist/css/bootstrap.min.css';
import "./home.css"
const Home = () => {
  return (
    <div id="home">
  
    <section className="hero-section d-flex align-items-center text-white">
  <div className="container text-center">
    <h1 className="display-3 fw-bold">
      Engineering Excellence for Tomorrow's Industry
    </h1>
    <p className="lead mb-4 fw-medium ">
      Leading the way in industrial innovation with cutting-edge engineering solutions
    </p>
    <div className="d-flex justify-content-center gap-3">
      <Link to="/products" className="btn btn-primary px-4 py-3">Explore Products</Link>
      <Link to="/contact" className="btn2 btn btn-outline-light px-4 py-3">Contact Us</Link>
    </div>
  </div>
</section>

    </div>
  )
}

export default Home
