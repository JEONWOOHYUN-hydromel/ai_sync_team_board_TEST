import { request } from "./client.js";

export function fetchExpenses() {
  return request("/expenses");
}

export function createExpense(payload) {
  return request("/expenses", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function fetchExpenseStatistics() {
  // TODO: Wire this after /expenses/statistics returns a real response.
  return request("/expenses/statistics");
}
