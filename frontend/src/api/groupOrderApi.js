import { request } from "./client.js";

export function fetchGroupOrders() {
  return request("/group-orders");
}

export function joinGroupOrder(orderId, payload) {
  // TODO: Show validation errors once backend implements real join checks.
  return request(`/group-orders/${orderId}/join`, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
