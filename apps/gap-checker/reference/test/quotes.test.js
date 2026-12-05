// Run with: node --test
import { test } from "node:test";
import assert from "node:assert/strict";
import { checkQuotes } from "../api/_quotes.js";

const text = "The freelancers log in to the company VPN with a username and password.";

test("a quote that is in the text is found", () => {
  assert.equal(checkQuotes(text, ["log in to the company VPN"])[0].found, true);
});

test("extra spaces and capital letters do not matter", () => {
  assert.equal(checkQuotes(text, ["THE  freelancers log in"])[0].found, true);
});

test("an invented quote is not found", () => {
  assert.equal(checkQuotes(text, ["The VPN requires a second factor."])[0].found, false);
});

test("an empty quote is not found", () => {
  assert.equal(checkQuotes(text, [""])[0].found, false);
});
