
import axios from "axios";
import FormData from "form-data";

import { env } from "../config/env";

export const predictMRI = async (file: Express.Multer.File) => {
  const formData = new FormData();

  formData.append(
    "file",
    file.buffer,
    {
      filename: file.originalname,
      contentType: file.mimetype
    }
  );

  const response = await axios.post(
    `${env.ML_SERVICE_URL}/api/v1/predict`,
    formData,
    {
      headers: {
        ...formData.getHeaders()
      },
      timeout: 120000,
      maxBodyLength: Infinity
    }
  );

  return response.data;
};
