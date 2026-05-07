import React from "react";
import Navbar from "../Components/Navbar";
import Contact from "../Components/contact";

const AboutPage = () => {
  return (
    <>
      <Navbar />
      <div style={{ paddingTop: "80px", minHeight: "80vh" }} className="bg-dark text-white d-flex align-items-center justify-content-center">
        <div className="container text-center">
          <h1 className="fw-bold mb-4">About DMAAN Engineering</h1>
          <p className="lead px-4">
            Founded with a vision for the future, DMAAN Engineering stands at the forefront of industrial innovation.
            We specialize in cutting-edge, sustainable engineering solutions that drive the next generation of industry.
          </p>
        </div>
      </div>
      <Contact />
    </>
  );
};

export default AboutPage;
