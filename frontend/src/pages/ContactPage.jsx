import React from "react";
import Navbar from "../Components/Navbar";
import Contact from "../Components/contact";

const ContactPage = () => {
  return (
    <>
      <Navbar />
      <div style={{ paddingTop: "80px", minHeight: "80vh" }} className="bg-dark text-white d-flex align-items-center justify-content-center">
        <div className="container text-center">
          <h1 className="fw-bold mb-4">Get In Touch</h1>
          <p className="lead mb-5">We'd love to hear from you. Reach out to us for more information on our engineering solutions.</p>
          <button className="btn btn-primary px-4 py-3" onClick={() => window.alert('Quote modal opening...')}>Request a Quote</button>
        </div>
      </div>
      <Contact />
    </>
  );
};

export default ContactPage;
