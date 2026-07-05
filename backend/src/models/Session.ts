// Placeholder — Session Mongoose schema
// TODO (Chaitanya): Fields: sessionId, number(ref ScamNumber), transcript?,
//                  status (pending/processing/complete/error), verdict?,
//                  confidenceScore?, auditTrail[], mlJobId, createdAt, updatedAt
import mongoose from "mongoose";
export const SessionSchema = new mongoose.Schema({}, { timestamps: true });
export const Session = mongoose.model("Session", SessionSchema);
