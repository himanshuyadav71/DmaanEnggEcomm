import React from "react";
import Navbar from "../Components/Navbar";
import Contact from "../Components/contact";

const ServicesPage = () => {
  return (
    <>
      <Navbar />
      <div style={{ paddingTop: "80px", minHeight: "80vh" }} className="bg-dark text-white d-flex align-items-center justify-content-center">
        <div className="container text-center">
          <h1 className="fw-bold mb-4">Our Services</h1>
          <p className="lead px-4 mb-5">
            We provide top-tier engineering consultating, equipment maintenance, and state-of-the-art facility planning.
          </p>
          <div className="row g-4">
            <div className="col-md-4">
              <div className="card bg-secondary text-white h-100 shadow-sm border-0">
                 <div className="card-body">
                   <h5 className="fw-semibold">Consulting</h5>
                   <p>Expert guidance on your most complex industrial projects.</p>
                 </div>
              </div>
            </div>
            <div className="col-md-4">
               <div className="card bg-secondary text-white h-100 shadow-sm border-0">
                 <div className="card-body">
                   <h5 className="fw-semibold">Implementation</h5>
                   <p>End-to-end setup of large scale engineering equipment.</p>
                 </div>
              </div>
            </div>
            <div className="col-md-4">
               <div className="card bg-secondary text-white h-100 shadow-sm border-0">
                 <div className="card-body">
                   <h5 className="fw-semibold">Maintenance</h5>
                   <p>Ongoing support and optimization for your facilities.</p>
                 </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      <Contact />
    </>
  );
};

export default ServicesPage;
