// The app's own check, in plain code: is each quote really in the pasted text?
// (Vercel does not turn files whose name starts with _ into web addresses.)
export function normalize(s) {
  return String(s)
    .toLowerCase()
    .replace(/[‘’]/g, "'")
    .replace(/[“”„]/g, '"')
    .replace(/\s+/g, " ")
    .trim();
}

export function checkQuotes(text, quotes) {
  const haystack = normalize(text);
  return (Array.isArray(quotes) ? quotes : []).map((q) => ({
    text: String(q),
    found: normalize(q).length > 0 && haystack.includes(normalize(q)),
  }));
}
