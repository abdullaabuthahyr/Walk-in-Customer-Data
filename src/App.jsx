import { useRef, useState } from "react";
import "./App.css";
import { saveCustomer } from "./storage";

const SERVICE_TYPES = [
  "Link Adjustments",
  "Estimation",
  "Cleaning",
  "Small work in the movement",
];

function todayISO() {
  return new Date().toISOString().slice(0, 10);
}

function emptyForm() {
  return {
    date_of_service: todayISO(),
    model_no: "",
    serial_no: "",
    dial: "",
    bracelet: "",
    screws: "",
    links: "",
    notes: "",
    customer_name: "",
    customer_phone: "",
    service_type: "",
    adjustment_type: "",
    adjustment_number: "",
    quoted_price: "",
  };
}

export default function App() {
  const [form, setForm] = useState(emptyForm);
  const [notice, setNotice] = useState(null);

  const fieldRefs = useRef({});

  function bindRef(name) {
    return (el) => {
      fieldRefs.current[name] = el;
    };
  }

  function setField(field, value) {
    setForm((prev) => ({ ...prev, [field]: value }));
  }

  function handleServiceChange(value) {
    setForm((prev) => ({
      ...prev,
      service_type: value,
      adjustment_type: value === "Link Adjustments" ? prev.adjustment_type : "",
      adjustment_number: value === "Link Adjustments" ? prev.adjustment_number : "",
      quoted_price: value === "Estimation" ? prev.quoted_price : "",
    }));
  }

  function fail(message, focusField) {
    setNotice({ type: "error", message });
    fieldRefs.current[focusField]?.focus();
  }

  function handleSave(event) {
    event.preventDefault();

    const date_of_service = form.date_of_service.trim();
    const model_no = form.model_no.trim();
    const serial_no = form.serial_no.trim();
    const dial = form.dial.trim();
    const bracelet = form.bracelet.trim();
    const screws = form.screws.trim();
    let links = form.links.trim();
    const notes = form.notes.trim();
    const customer_name = form.customer_name.trim();
    const customer_phone = form.customer_phone.trim();
    const service_type = form.service_type.trim();

    if (!date_of_service) return fail("Please enter the date of service.", "date_of_service");
    if (!model_no) return fail("Please enter Model #.", "model_no");
    if (!serial_no) return fail("Please enter Serial #.", "serial_no");
    if (!customer_name) return fail("Please enter customer name.", "customer_name");
    if (!customer_phone) return fail("Please enter customer phone number.", "customer_phone");
    if (!service_type) return fail("Please select the type of service.");

    let quoted_price = null;
    if (service_type === "Estimation") {
      const rawPrice = form.quoted_price.trim();
      if (!rawPrice) return fail("Please enter the Quoted Price (SAR).", "quoted_price");

      const parsedPrice = Number(rawPrice);
      if (!Number.isFinite(parsedPrice) || parsedPrice <= 0) {
        return fail("Quoted Price must be a positive number.", "quoted_price");
      }
      quoted_price = Math.round(parsedPrice * 100) / 100;
    }

    if (service_type === "Link Adjustments") {
      const adjustment_type = form.adjustment_type.trim();
      const rawNumber = form.adjustment_number.trim();

      if (!adjustment_type) return fail("Please select Added or Removed.", "adjustment_type");
      if (!rawNumber) return fail("Please enter the number of links.", "adjustment_number");

      const adjustment_number = Number(rawNumber);
      if (!Number.isInteger(adjustment_number) || adjustment_number <= 0) {
        return fail("Number of links must be a positive whole number.", "adjustment_number");
      }

      links = adjustment_type === "Added"
        ? `${adjustment_number} added`
        : `${adjustment_number} removed`;
    }

    const record = saveCustomer({
      date_of_service,
      model_no,
      serial_no,
      dial,
      bracelet,
      screws,
      links,
      notes,
      customer_name,
      customer_phone,
      service_type,
      quoted_price,
    });

    setNotice({
      type: "success",
      message: `Customer information saved successfully! Record ID: ${record.id}`,
    });
    setForm(emptyForm());
  }

  function handleClear() {
    setForm(emptyForm());
    setNotice(null);
    fieldRefs.current.model_no?.focus();
  }

  return (
    <div className="page">
      <img className="background-logo" src="/images/company-logo.png" alt="" aria-hidden="true" />

      <div className="content">
        <header className="header">
          <img className="brand-logo" src="/images/rolex-logo.jpg" alt="Rolex" />
          <h1>Walk-In Customer Data Entry</h1>
          <img className="brand-logo" src="/images/tudor-logo.png" alt="Tudor" />
        </header>

        {notice && (
          <div className={`notice notice-${notice.type}`} role="status">
            {notice.message}
          </div>
        )}

        <form className="form" onSubmit={handleSave}>
          <fieldset className="panel">
            <legend>Customer Information</legend>

            <label className="field">
              <span>Date of Service:</span>
              <input
                ref={bindRef("date_of_service")}
                type="text"
                value={form.date_of_service}
                onChange={(e) => setField("date_of_service", e.target.value)}
              />
            </label>

            <label className="field">
              <span>Customer Name:</span>
              <input
                ref={bindRef("customer_name")}
                type="text"
                value={form.customer_name}
                onChange={(e) => setField("customer_name", e.target.value)}
              />
            </label>

            <label className="field">
              <span>Customer Phone:</span>
              <input
                ref={bindRef("customer_phone")}
                type="text"
                value={form.customer_phone}
                onChange={(e) => setField("customer_phone", e.target.value)}
              />
            </label>
          </fieldset>

          <fieldset className="panel">
            <legend>Watch Information</legend>

            <label className="field">
              <span>Model #:</span>
              <input
                ref={bindRef("model_no")}
                type="text"
                value={form.model_no}
                onChange={(e) => setField("model_no", e.target.value)}
              />
            </label>

            <label className="field">
              <span>Serial #:</span>
              <input
                ref={bindRef("serial_no")}
                type="text"
                value={form.serial_no}
                onChange={(e) => setField("serial_no", e.target.value)}
              />
            </label>

            <label className="field">
              <span>Dial:</span>
              <input
                type="text"
                value={form.dial}
                onChange={(e) => setField("dial", e.target.value)}
              />
            </label>

            <label className="field">
              <span>Bracelet:</span>
              <input
                type="text"
                value={form.bracelet}
                onChange={(e) => setField("bracelet", e.target.value)}
              />
            </label>

            <label className="field">
              <span>Screws:</span>
              <input
                type="text"
                value={form.screws}
                onChange={(e) => setField("screws", e.target.value)}
              />
            </label>

            <label className="field">
              <span>Links:</span>
              <input
                type="text"
                value={form.links}
                onChange={(e) => setField("links", e.target.value)}
                disabled={form.service_type === "Link Adjustments"}
                placeholder={form.service_type === "Link Adjustments" ? "Set below" : ""}
              />
            </label>

            <label className="field field-notes">
              <span>Notes:</span>
              <textarea
                rows={4}
                value={form.notes}
                onChange={(e) => setField("notes", e.target.value)}
              />
            </label>
          </fieldset>

          <fieldset className="panel">
            <legend>Type of Service</legend>

            <div className="service-options">
              {SERVICE_TYPES.map((option) => (
                <label key={option} className="radio">
                  <input
                    type="radio"
                    name="service_type"
                    value={option}
                    checked={form.service_type === option}
                    onChange={(e) => handleServiceChange(e.target.value)}
                  />
                  <span>{option}</span>
                </label>
              ))}
            </div>

            {form.service_type === "Link Adjustments" && (
              <div className="conditional-row">
                <span className="conditional-label">Link Adjustment:</span>
                <select
                  ref={bindRef("adjustment_type")}
                  value={form.adjustment_type}
                  onChange={(e) => setField("adjustment_type", e.target.value)}
                >
                  <option value="">Select…</option>
                  <option value="Added">Added</option>
                  <option value="Removed">Removed</option>
                </select>
                <input
                  ref={bindRef("adjustment_number")}
                  type="number"
                  min="1"
                  step="1"
                  className="number-input"
                  placeholder="# of links"
                  value={form.adjustment_number}
                  onChange={(e) => setField("adjustment_number", e.target.value)}
                />
              </div>
            )}

            {form.service_type === "Estimation" && (
              <div className="conditional-row">
                <span className="conditional-label">Quoted Price (SAR):</span>
                <input
                  ref={bindRef("quoted_price")}
                  type="number"
                  min="0"
                  step="0.01"
                  value={form.quoted_price}
                  onChange={(e) => setField("quoted_price", e.target.value)}
                />
              </div>
            )}
          </fieldset>

          <div className="actions">
            <button type="submit" className="btn btn-primary">
              SAVE
            </button>
            <button type="button" className="btn btn-secondary" onClick={handleClear}>
              CLEAR
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
