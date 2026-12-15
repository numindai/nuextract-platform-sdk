# coding: utf-8

# flake8: noqa
"""
NuExtract Platform

 NB: you can also interact with this API via the [Python SDK](https://github.com/numindai/nuextract-platform-sdk).  ## Extracting Information from Documents  Once your structured extraction project is ready, submit a document to the endpoint:  `https://nuextract.ai/api/structured-extraction/{structuredProjectId}/jobs`  To use it, you need:  - To create an API key in the [Account section](https://nuextract.ai/app/user?content=api) - To replace `{structuredProjectId}` by the project ID found in the API tab of the structured extraction project  This endpoint creates an asynchronous extraction job. Use the returned `jobId` to retrieve the result from:  `https://nuextract.ai/api/structured-extraction/jobs/{structuredExtractionJobId}`  You can test your extraction endpoint in your terminal using this command-line example with curl (make sure that you replace values of `STRUCTURED_PROJECT_ID` and `NUEXTRACT_API_KEY`):  ```bash NUEXTRACT_API_KEY=\"_your_api_key_here_\"; \\ STRUCTURED_PROJECT_ID=\"a24fd84a-44ab-4fd4-95a9-bebd46e4768b\"; \\ JOB_ID=$(curl \"https://nuextract.ai/api/structured-extraction/${STRUCTURED_PROJECT_ID}/jobs\" \\   -X POST \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" \\   -F \"file=@${FILE_NAME}\" | jq -r '.jobId')  curl \"https://nuextract.ai/api/structured-extraction/jobs/${JOB_ID}\" \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" ```  You can also use the [Python SDK](https://github.com/numindai/nuextract-platform-sdk#documentation), by replacing the `project_id`, `api_key` and request values in the following code:  ```python import asyncio from numind import NuMindAsync  client = NuMindAsync(api_key=api_key) requests = [{}]  async def main():     return [         await client.extract_structured_data(project_id, **request_kwargs)         for request_kwargs in requests     ]  responses = asyncio.run(main()) ```  ## Using the Platform via API  Everything you can do on the web platform can be done via API -  check the [user guide](https://www.notion.so/User-Guide-17c16b1df8c580d3a579ebfb24ddbea7?pvs=21) to learn about how the platform works.  This can be useful to create projects automatically, or to make your production more robust for example.  ### Main resources  - **Structured Extraction Project** - user project for structured extraction, identified by `structuredProjectId` - **Content Extraction Project** - user project for content extraction, identified by `contentProjectId` - **File** - uploaded file,  identified by `fileId`, stored up to two weeks if not tied to an **Example** - **Document** - internal representation of a document, identified by `documentId`, created from a File, stored up to two weeks if not tied to an Example - **Example** - document-extraction pair given to teach NuExtract, identified by `structuredExampleId`, created from a Document - **Job** - asynchronous extraction task, identified by `structuredExtractionJobId`  ### Most common API operations  #### Structured extraction  - Creating a **Structured Extraction Project** via `POST /api/structured-extraction` - Changing the template of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}` - Changing settings of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a structured extraction **Job** via `POST /api/structured-extraction/{structuredProjectId}/jobs` - Reading a structured extraction **Job** result via `GET /api/structured-extraction/jobs/{structuredExtractionJobId}` - Starting a localization **Job** from a completed structured extraction via `POST /api/localization/jobs/from-extraction/{sourceJobId}` - Starting a localization **Job** from a document and extraction JSON via `POST /api/localization/jobs/document/{documentId}` - Starting a localization **Job** from an uploaded file and extraction JSON via multipart `POST /api/localization/jobs` - Reading localization via `GET /api/localization/jobs/{localizationJobId}` (check progress with `GET /api/jobs/{localizationJobId}/status`) - Starting a confidence scoring **Job** from a completed structured extraction via `POST /api/confidence-scoring/jobs/from-extraction/{sourceJobId}` - Starting a confidence scoring **Job** from a document, template and extraction JSON via `POST /api/confidence-scoring/jobs/document/{documentId}` - Starting a confidence scoring **Job** from an uploaded file, template and extraction JSON via multipart `POST /api/confidence-scoring/jobs` - Reading confidence scores via `GET /api/confidence-scoring/jobs/{confidenceJobId}` (check progress with `GET /api/jobs/{confidenceJobId}/status`) - Adding an **Example** to a **Structured Extraction Project** via `POST /api/structured-extraction/{structuredProjectId}/examples`  #### Content extraction  - Creating a **Content Extraction Project** via `POST /api/content-extraction` - Changing settings of a **Content Extraction Project** via `PATCH /api/content-extraction/{contentProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a content extraction **Job** via `POST /api/content-extraction/jobs` - Reading a content extraction **Job** result via `GET /api/content-extraction/jobs/{contentExtractionJobId}`  ## Testing with a temporary authorization  This documentation allows you to directly test the API. From the [platform API reference](https://nuextract.ai/doc), requests use your session automatically. Otherwise, click on \"Authorize\", then on \"Authorize\" under `oauth2Auth`, and sign in. You can then open an API endpoint, e.g. `POST /api/structured-extraction/{structuredProjectId}/jobs`, press “Try it out”, fill out the body, and press “Execute” to start a job.

The version of the OpenAPI document:
Generated by OpenAPI Generator (https://openapi-generator.tech)

Do not edit the class manually.
"""  # noqa: E501

# import models into model package
from numind.models.bounding_box import BoundingBox
from numind.models.confidence_example import ConfidenceExample
from numind.models.confidence_parameters import ConfidenceParameters
from numind.models.confidence_response import ConfidenceResponse
from numind.models.confidence_settings import ConfidenceSettings
from numind.models.content import Content
from numind.models.content_extraction_response import ContentExtractionResponse
from numind.models.content_project_response import ContentProjectResponse
from numind.models.content_project_settings_response import (
    ContentProjectSettingsResponse,
)
from numind.models.content_project_settings_response_image_width import (
    ContentProjectSettingsResponseImageWidth,
)
from numind.models.content_project_settings_response_rasterization_dpi import (
    ContentProjectSettingsResponseRasterizationDPI,
)
from numind.models.content_project_settings_response_top_k import (
    ContentProjectSettingsResponseTopK,
)
from numind.models.content_settings_patch import ContentSettingsPatch
from numind.models.convert_request import ConvertRequest
from numind.models.create_content_project_request import CreateContentProjectRequest
from numind.models.create_or_update_structured_example_request import (
    CreateOrUpdateStructuredExampleRequest,
)
from numind.models.create_structured_project_request import (
    CreateStructuredProjectRequest,
)
from numind.models.discarded_localization_item import DiscardedLocalizationItem
from numind.models.document_info import DocumentInfo
from numind.models.document_response import DocumentResponse
from numind.models.error import Error
from numind.models.file_confidence_parameters import FileConfidenceParameters
from numind.models.file_response import FileResponse
from numind.models.health_response import HealthResponse
from numind.models.image_info import ImageInfo
from numind.models.import_project_response import ImportProjectResponse
from numind.models.inference_status import InferenceStatus
from numind.models.inference_status_response import InferenceStatusResponse
from numind.models.inference_validation_error import InferenceValidationError
from numind.models.information_response import InformationResponse
from numind.models.invalid_information import InvalidInformation
from numind.models.job_id_response import JobIdResponse
from numind.models.job_report_response import JobReportResponse
from numind.models.job_status_response import JobStatusResponse
from numind.models.localization_parameters import LocalizationParameters
from numind.models.localization_response import LocalizationResponse
from numind.models.localization_settings import LocalizationSettings
from numind.models.localization_value import LocalizationValue
from numind.models.paginated_response_t import PaginatedResponseT
from numind.models.post_processing_error_response import PostProcessingErrorResponse
from numind.models.post_processing_repair_response import PostProcessingRepairResponse
from numind.models.post_processing_report_response import PostProcessingReportResponse
from numind.models.reference_project_response import ReferenceProjectResponse
from numind.models.service_status import ServiceStatus
from numind.models.structured import Structured
from numind.models.structured_example_response import StructuredExampleResponse
from numind.models.structured_extraction_response import StructuredExtractionResponse
from numind.models.structured_inference_example import StructuredInferenceExample
from numind.models.structured_project_response import StructuredProjectResponse
from numind.models.structured_project_settings_response import (
    StructuredProjectSettingsResponse,
)
from numind.models.structured_settings_patch import StructuredSettingsPatch
from numind.models.template_request import TemplateRequest
from numind.models.template_response import TemplateResponse
from numind.models.text_info import TextInfo
from numind.models.text_request import TextRequest
from numind.models.update_content_project_request import UpdateContentProjectRequest
from numind.models.update_structured_project_request import (
    UpdateStructuredProjectRequest,
)
from numind.models.valid_information import ValidInformation
from numind.models.version_response import VersionResponse
