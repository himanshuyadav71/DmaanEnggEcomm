import React from "react";
import Navbar from "../Components/Navbar";
import Home from "../Components/Home";
import Product from "../Components/product";
import Contact from "../Components/contact";

const HomePage = () => {
  return (
    <>
      <Navbar />
      <Home />
      <Product />
      <Contact />
    </>
  );
};

export default HomePage;
