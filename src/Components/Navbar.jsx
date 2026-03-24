import React, { useState } from "react";
import 'bootstrap/dist/css/bootstrap.min.css';
import { Link } from "react-router-dom"; 
import FeedbackForm from "./FeedbackForm";
import "./navbar.css";

const Navbar = () => {
  const [showModal, setShowModal] = useState(false);

  const handleShow = () => setShowModal(true);
  const handleClose = () => setShowModal(false);
  return (
    <div>
      <nav className="navbar fixed-top navbar-expand-lg navbar-light bg-white shadow-sm px-4">
        <Link className="navbar-dmaan text-decoration-none text-dark fs-4" to="/">
          <img className="logo" src="/src/Components/img/dmaan-logo.png" alt="dmaanlogo" style={{height: "35px", marginRight: "10px"}} />
          DMAAN <span className="fw-semibold">Engineering</span>
        </Link>
        <button
          className="navbar-toggler"
          type="button"
          data-bs-toggle="collapse"
          data-bs-target="#navbarNav"
        >
          <span className="navbar-toggler-icon"></span>
        </button>
        <div className="collapse navbar-collapse justify-content-end" id="navbarNav">
          <ul className="navbar-nav fw-medium fs-5">
            <li className="nav-item"> 
              <Link className="nav-link cursor-pointer no-copy" to="/">Home</Link>
            </li>
            <li className="nav-item">
              <Link className="nav-link cursor-pointer no-copy" to="/about">About</Link>
            </li>
            <li className="nav-item">
              <Link className="nav-link cursor-pointer no-copy" to="/products">Product</Link>
            </li>
            <li className="nav-item">
              <Link className="nav-link cursor-pointer no-copy" to="/services">Services</Link>
            </li>
            <li className="nav-item">
              <Link className="nav-link cursor-pointer no-copy" to="/contact">Contact</Link>
            </li>
          </ul>
          <button className="btn btn-primary ms-3" onClick={handleShow}>Get Quote</button>
        </div>
      </nav>
      <FeedbackForm show={showModal} handleClose={handleClose} />
    </div>
  );
};

export default Navbar;
