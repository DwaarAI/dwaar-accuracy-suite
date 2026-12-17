import OpenAI from "openai";

const OPENAI_KEY = "sk-proj-StgmYdXrUYxuXTZ25RgFzM1PnMsGIVxcXTpMktNGI8Xy7asp";

export const openai = new OpenAI({ apiKey: OPENAI_KEY });
