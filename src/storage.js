const STORAGE_KEY = "walkInCustomers";

function readAll() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    return raw ? JSON.parse(raw) : [];
  } catch {
    return [];
  }
}

function writeAll(records) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(records));
}

export function getCustomers() {
  return readAll();
}

export function saveCustomer(customer) {
  const records = readAll();
  const nextId = records.reduce((max, record) => Math.max(max, record.id), 0) + 1;
  const record = {
    id: nextId,
    created_at: new Date().toISOString().slice(0, 19).replace("T", " "),
    ...customer,
  };
  records.push(record);
  writeAll(records);
  return record;
}
