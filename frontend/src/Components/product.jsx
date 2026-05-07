import React from "react";
import { Link } from "react-router-dom";
import "bootstrap/dist/css/bootstrap.min.css";
import 'bootstrap-icons/font/bootstrap-icons.css';

import "./product.css";
import products from './products_data/data';
const product = () => {
  return (
    
    <section className="product-section py-5 text-center d-flex flex-column align-items-center justify-content-center color" id="product" >
      
      <div className="container">
        <h2 className="mb-5 fw-bold">Our Products</h2>
        <div className="row g-4 justify-content-center">
          {products.map((product, index) => (
            <div className="col-md-6 col-lg-4" key={index}>
              <div className="card h-100 shadow-sm">
                <img
                  src={product.image}
                  className="card-img-top"
                  alt={product.title}
                />
                <div className="card-body text-start">
                  <h5 className="card-title fw-semibold">{product.title}</h5>
                  <p className="card-text">{product.description}</p>
                  <Link to="/contact" className="btn-link p-0 text-decoration-none">
                    Learn More <i className="bi bi-arrow-right ms-1"></i>
                  </Link>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

export default product;
