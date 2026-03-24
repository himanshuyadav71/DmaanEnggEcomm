import React from 'react';
import { Link } from "react-router-dom";
import "bootstrap/dist/css/bootstrap.min.css";
import 'bootstrap-icons/font/bootstrap-icons.css';
const Contact = () => {
  return (
    <footer className="bg-dark text-light py-5" id='contact'>
      <div className="container">
        <div className="row">

        
          <div className="col-md-3 mb-4">
            <h5><span className="text-primary">DMAAN</span> Engineering</h5>
            <p className="small">
              Leading the way in industrial innovation with cutting-edge engineering solutions.
            </p>
          </div>

       
          <div className="col-md-3 mb-4">
            <h6 className="fw-bold">Quick Links</h6>
            <ul className="list-unstyled">
              <li><Link to="/" className="text-decoration-none text-light small">Home</Link></li>
              <li><Link to="/about" className="text-decoration-none text-light small">About</Link></li>
              <li><Link to="/products" className="text-decoration-none text-light small">Products</Link></li>
              <li><Link to="/services" className="text-decoration-none text-light small">Services</Link></li>
              <li><Link to="/contact" className="text-decoration-none text-light small">Contact</Link></li>
            </ul>
          </div>

          <div className="col-md-3 mb-4">
            <h6 className="fw-bold">Contact Info</h6>
            <ul className="list-unstyled small">
              <li><i className="bi bi-geo-alt-fill me-2"></i>123 Industrial Ave, City</li>
              <li><i className="bi bi-telephone-fill me-2"></i>+1 234 567 890</li>
              <li><i className="bi bi-envelope-fill me-2"></i>info@dmaan.com</li>
            </ul>
          </div>

          
          <div className="col-md-3 mb-4">
            <h6 className="fw-bold">Follow Us</h6>
            <div className="d-flex gap-3 mt-2">
              <a href="#" className="text-light fs-5"><i className="bi bi-linkedin"></i></a>
              <a href="#" className="text-light fs-5"><i className="bi bi-twitter"></i></a>
              <a href="#" className="text-light fs-5"><i className="bi bi-facebook"></i></a>
              <a href="#" className="text-light fs-5"><i className="bi bi-instagram"></i></a>
            </div>
          </div>

        </div>
        <hr className="border-light" />
        <div className="text-center small no-copy ">
          © 2025 Dmaan Engineering. All rights reserved.
        </div>
      </div>
    </footer>
  );
};

export default Contact;
