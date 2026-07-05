// Placeholder — AlertLog Mongoose schema (immutable audit trail)
// TODO (Chaitanya): Fields: alertId, sessionId(ref Session), number(ref ScamNumber),
//                  severity (low/medium/high/critical), auditSteps[{node, timestamp, inputHash, outputJson}],
//                  alertDocument (MHA-format text), webhookSent (bool), webhookTimestamp?, createdAt
// NOTE: This collection should be append-only — no updates after creation
import mongoose from "mongoose";
export const AlertLogSchema = new mongoose.Schema({}, { timestamps: true });
export const AlertLog = mongoose.model("AlertLog", AlertLogSchema);
