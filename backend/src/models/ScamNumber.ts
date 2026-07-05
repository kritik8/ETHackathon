// Placeholder — ScamNumber Mongoose schema
// TODO (Chaitanya): Define full schema
// Fields: phoneE164, countryCode, flagCount, confidenceScore, modusOperandi[],
//         linkedNumbers[], linkedAccounts[], lastSeen, createdAt, updatedAt
import mongoose from "mongoose";
export const ScamNumberSchema = new mongoose.Schema({}, { timestamps: true });
export const ScamNumber = mongoose.model("ScamNumber", ScamNumberSchema);
