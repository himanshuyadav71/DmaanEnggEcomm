import React from "react";
import "bootstrap/dist/css/bootstrap.min.css";

const FeedbackForm = ({ show, handleClose }) => {
  if (!show) return null;

  return (
    <>
      <div className="modal show fade d-block" tabIndex="-1">
        <div className="modal-dialog modal-dialog-centered">
          <div className="modal-content shadow-lg rounded-4">
            <div className="modal-header border-0 pb-0">
              <h5 className="modal-title w-100  text-center fw-semibold text-primary ">
                Request a Quote
              </h5>
              <button
                type="button"
                className="btn-close"
                onClick={handleClose}
              ></button>
            </div>
            <div className="modal-body pt-0">

            <form>
  <div className="mb-3">
    <label className="form-label fw-medium">Name</label>
    <input
      type="text"
      className="form-control form-control-lg"
      placeholder="Enter your name"
      name="name"
    />
  </div>

  <div className="mb-3">
    <label className="form-label fw-medium">Email Address</label>
    <input
      type="email"
      className="form-control form-control-lg"
      placeholder="Enter your email"
      name="email"
    />
  </div>

  <div className="mb-3">
    <label className="form-label fw-medium">Phone Number</label>
    <input
      type="tel"
      className="form-control form-control-lg"
      placeholder="Enter your phone number"
      name="phone"
    />
  </div>

  <div className="mb-3">
    <label className="form-label fw-medium">Subject</label>
    <input
      type="text"
      className="form-control form-control-lg"
      placeholder="Enter subject"
      name="subject"
    />
  </div>

  <div className="mb-3">
    <label className="form-label fw-medium">Description</label>
    <textarea
      className="form-control form-control-lg rounded-3 p-3"
      rows="4"
      placeholder="Enter your description"
      name="description"
      style={{ resize: "none" }}
    ></textarea>
  </div>

  <div className="text-center">
    <button
      type="submit"
      className="btn btn-success px-5 py-2 fs-5 rounded-pill"
    >
      Submit
    </button>
  </div>
</form>

            </div>
          </div>
        </div>
      </div>
      <div className="modal-backdrop fade show"></div>
    </>
  );
};

export default FeedbackForm;
