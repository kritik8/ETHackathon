// Placeholder — Report Mongoose schema
// TODO (Chaitanya): Fields: reportId, number(ref ScamNumber), reporterIp (hashed),
//                  description, callerName?, callTimestamp?, createdAt
import mongoose from "mongoose";
export const ReportSchema = new mongoose.Schema({}, { timestamps: true });
export const Report = mongoose.model("Report", ReportSchema);
