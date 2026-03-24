import React from "react";
import Navbar from "../Components/Navbar";
import Product from "../Components/product";
import Contact from "../Components/contact";

const ProductsPage = () => {
  return (
    <>
      <Navbar />
      <div style={{ paddingTop: "80px", minHeight: "80vh" }} className="bg-dark text-white">
        <Product />
      </div>
      <Contact />
    </>
  );
};

export default ProductsPage;
