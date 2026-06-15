import { request } from "./client.js";

export function fetchMenus() {
  return request("/menus");
}

export function recommendMenus(payload) {
  return request("/menus/recommend", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
