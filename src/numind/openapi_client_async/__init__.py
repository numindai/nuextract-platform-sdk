# coding: utf-8

# flake8: noqa

"""
NuExtract Platform

 NB: you can also interact with this API via the [Python SDK](https://github.com/numindai/nuextract-platform-sdk).  ## Extracting Information from Documents  Once your structured extraction project is ready, submit a document to the endpoint:  `https://nuextract.ai/api/structured-extraction/{structuredProjectId}/jobs`  To use it, you need:  - To create an API key in the [Account section](https://nuextract.ai/app/user?content=api) - To replace `{structuredProjectId}` by the project ID found in the API tab of the structured extraction project  This endpoint creates an asynchronous extraction job. Use the returned `jobId` to retrieve the result from:  `https://nuextract.ai/api/structured-extraction/jobs/{structuredExtractionJobId}`  You can test your extraction endpoint in your terminal using this command-line example with curl (make sure that you replace values of `STRUCTURED_PROJECT_ID` and `NUEXTRACT_API_KEY`):  ```bash NUEXTRACT_API_KEY=\"_your_api_key_here_\"; \\ STRUCTURED_PROJECT_ID=\"a24fd84a-44ab-4fd4-95a9-bebd46e4768b\"; \\ JOB_ID=$(curl \"https://nuextract.ai/api/structured-extraction/${STRUCTURED_PROJECT_ID}/jobs\" \\   -X POST \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" \\   -F \"file=@${FILE_NAME}\" | jq -r '.jobId')  curl \"https://nuextract.ai/api/structured-extraction/jobs/${JOB_ID}\" \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" ```  You can also use the [Python SDK](https://github.com/numindai/nuextract-platform-sdk#documentation), by replacing the `project_id`, `api_key` and request values in the following code:  ```python import asyncio from numind import NuMindAsync  client = NuMindAsync(api_key=api_key) requests = [{}]  async def main():     return [         await client.extract_structured_data(project_id, **request_kwargs)         for request_kwargs in requests     ]  responses = asyncio.run(main()) ```  ## Using the Platform via API  Everything you can do on the web platform can be done via API -  check the [user guide](https://www.notion.so/User-Guide-17c16b1df8c580d3a579ebfb24ddbea7?pvs=21) to learn about how the platform works.  This can be useful to create projects automatically, or to make your production more robust for example.  ### Main resources  - **Structured Extraction Project** - user project for structured extraction, identified by `structuredProjectId` - **Content Extraction Project** - user project for content extraction, identified by `contentProjectId` - **File** - uploaded file,  identified by `fileId`, stored up to two weeks if not tied to an **Example** - **Document** - internal representation of a document, identified by `documentId`, created from a File, stored up to two weeks if not tied to an Example - **Example** - document-extraction pair given to teach NuExtract, identified by `structuredExampleId`, created from a Document - **Job** - asynchronous extraction task, identified by `structuredExtractionJobId`  ### Most common API operations  #### Structured extraction  - Creating a **Structured Extraction Project** via `POST /api/structured-extraction` - Changing the template of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}` - Changing settings of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a structured extraction **Job** via `POST /api/structured-extraction/{structuredProjectId}/jobs` - Reading a structured extraction **Job** result via `GET /api/structured-extraction/jobs/{structuredExtractionJobId}` - Starting a localization **Job** from a completed structured extraction via `POST /api/localization/jobs/from-extraction/{sourceJobId}` - Starting a localization **Job** from a document and extraction JSON via `POST /api/localization/jobs/document/{documentId}` - Starting a localization **Job** from an uploaded file and extraction JSON via multipart `POST /api/localization/jobs` - Reading localization via `GET /api/localization/jobs/{localizationJobId}` (check progress with `GET /api/jobs/{localizationJobId}/status`) - Starting a confidence scoring **Job** from a completed structured extraction via `POST /api/confidence-scoring/jobs/from-extraction/{sourceJobId}` - Starting a confidence scoring **Job** from a document, template and extraction JSON via `POST /api/confidence-scoring/jobs/document/{documentId}` - Starting a confidence scoring **Job** from an uploaded file, template and extraction JSON via multipart `POST /api/confidence-scoring/jobs` - Reading confidence scores via `GET /api/confidence-scoring/jobs/{confidenceJobId}` (check progress with `GET /api/jobs/{confidenceJobId}/status`) - Adding an **Example** to a **Structured Extraction Project** via `POST /api/structured-extraction/{structuredProjectId}/examples`  #### Content extraction  - Creating a **Content Extraction Project** via `POST /api/content-extraction` - Changing settings of a **Content Extraction Project** via `PATCH /api/content-extraction/{contentProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a content extraction **Job** via `POST /api/content-extraction/jobs` - Reading a content extraction **Job** result via `GET /api/content-extraction/jobs/{contentExtractionJobId}`  ## Testing with a temporary authorization  This documentation allows you to directly test the API. From the [platform API reference](https://nuextract.ai/doc), requests use your session automatically. Otherwise, click on \"Authorize\", then on \"Authorize\" under `oauth2Auth`, and sign in. You can then open an API endpoint, e.g. `POST /api/structured-extraction/{structuredProjectId}/jobs`, press “Try it out”, fill out the body, and press “Execute” to start a job.

The version of the OpenAPI document:
Generated by OpenAPI Generator (https://openapi-generator.tech)

Do not edit the class manually.
"""  # noqa: E501

__version__ = "1.0.0"

# Define package exports
__all__ = [
    "ConfidenceScoringApi",
    "ContentExtractionApi",
    "ContentExtractionProjectManagementApi",
    "DefaultApi",
    "DocumentsApi",
    "FilesApi",
    "InferenceApi",
    "JobsApi",
    "LocalizationApi",
    "ProjectImportExportApi",
    "StructuredDataExtractionApi",
    "StructuredExtractionExamplesApi",
    "StructuredExtractionProjectManagementApi",
    "TemplateGenerationApi",
    "ApiResponse",
    "ApiClient",
    "Configuration",
    "OpenApiException",
    "ApiTypeError",
    "ApiValueError",
    "ApiKeyError",
    "ApiAttributeError",
    "ApiException",
    "BadRequestException",
    "NotFoundException",
    "UnauthorizedException",
    "ForbiddenException",
    "ServiceException",
    "ConflictException",
    "UnprocessableEntityException",
    "BoundingBox",
    "ConfidenceExample",
    "ConfidenceParameters",
    "ConfidenceResponse",
    "ConfidenceSettings",
    "Content",
    "ContentExtractionResponse",
    "ContentProjectResponse",
    "ContentProjectSettingsResponse",
    "ContentProjectSettingsResponseImageWidth",
    "ContentProjectSettingsResponseRasterizationDPI",
    "ContentProjectSettingsResponseTopK",
    "ContentSettingsPatch",
    "ConvertRequest",
    "CreateContentProjectRequest",
    "CreateOrUpdateStructuredExampleRequest",
    "CreateStructuredProjectRequest",
    "DiscardedLocalizationItem",
    "DocumentInfo",
    "DocumentResponse",
    "Error",
    "FileConfidenceParameters",
    "FileResponse",
    "HealthResponse",
    "ImageInfo",
    "ImportProjectResponse",
    "InferenceStatus",
    "InferenceStatusResponse",
    "InferenceValidationError",
    "InformationResponse",
    "InvalidInformation",
    "JobIdResponse",
    "JobReportResponse",
    "JobStatusResponse",
    "LocalizationParameters",
    "LocalizationResponse",
    "LocalizationSettings",
    "LocalizationValue",
    "PaginatedResponseT",
    "PostProcessingErrorResponse",
    "PostProcessingRepairResponse",
    "PostProcessingReportResponse",
    "ReferenceProjectResponse",
    "ServiceStatus",
    "Structured",
    "StructuredExampleResponse",
    "StructuredExtractionResponse",
    "StructuredInferenceExample",
    "StructuredProjectResponse",
    "StructuredProjectSettingsResponse",
    "StructuredSettingsPatch",
    "TemplateRequest",
    "TemplateResponse",
    "TextInfo",
    "TextRequest",
    "UpdateContentProjectRequest",
    "UpdateStructuredProjectRequest",
    "ValidInformation",
    "VersionResponse",
]

# import apis into sdk package
from numind.openapi_client_async.api.confidence_scoring_api import (
    ConfidenceScoringApi as ConfidenceScoringApi,
)
from numind.openapi_client_async.api.content_extraction_api import (
    ContentExtractionApi as ContentExtractionApi,
)
from numind.openapi_client_async.api.content_extraction_project_management_api import (
    ContentExtractionProjectManagementApi as ContentExtractionProjectManagementApi,
)
from numind.openapi_client_async.api.default_api import DefaultApi as DefaultApi
from numind.openapi_client_async.api.documents_api import DocumentsApi as DocumentsApi
from numind.openapi_client_async.api.files_api import FilesApi as FilesApi
from numind.openapi_client_async.api.inference_api import InferenceApi as InferenceApi
from numind.openapi_client_async.api.jobs_api import JobsApi as JobsApi
from numind.openapi_client_async.api.localization_api import (
    LocalizationApi as LocalizationApi,
)
from numind.openapi_client_async.api.project_import_export_api import (
    ProjectImportExportApi as ProjectImportExportApi,
)
from numind.openapi_client_async.api.structured_data_extraction_api import (
    StructuredDataExtractionApi as StructuredDataExtractionApi,
)
from numind.openapi_client_async.api.structured_extraction_examples_api import (
    StructuredExtractionExamplesApi as StructuredExtractionExamplesApi,
)
from numind.openapi_client_async.api.structured_extraction_project_management_api import (
    StructuredExtractionProjectManagementApi as StructuredExtractionProjectManagementApi,
)
from numind.openapi_client_async.api.template_generation_api import (
    TemplateGenerationApi as TemplateGenerationApi,
)

# import ApiClient
from numind.api_response import ApiResponse as ApiResponse
from numind.openapi_client_async.api_client import ApiClient as ApiClient
from numind.openapi_client_async.configuration import Configuration as Configuration
from numind.exceptions import OpenApiException as OpenApiException
from numind.exceptions import ApiTypeError as ApiTypeError
from numind.exceptions import ApiValueError as ApiValueError
from numind.exceptions import ApiKeyError as ApiKeyError
from numind.exceptions import ApiAttributeError as ApiAttributeError
from numind.exceptions import ApiException as ApiException
from numind.exceptions import BadRequestException as BadRequestException
from numind.exceptions import NotFoundException as NotFoundException
from numind.exceptions import UnauthorizedException as UnauthorizedException
from numind.exceptions import ForbiddenException as ForbiddenException
from numind.exceptions import ServiceException as ServiceException
from numind.exceptions import ConflictException as ConflictException
from numind.exceptions import (
    UnprocessableEntityException as UnprocessableEntityException,
)

# import models into sdk package
from numind.models.bounding_box import BoundingBox as BoundingBox
from numind.models.confidence_example import ConfidenceExample as ConfidenceExample
from numind.models.confidence_parameters import (
    ConfidenceParameters as ConfidenceParameters,
)
from numind.models.confidence_response import ConfidenceResponse as ConfidenceResponse
from numind.models.confidence_settings import ConfidenceSettings as ConfidenceSettings
from numind.models.content import Content as Content
from numind.models.content_extraction_response import (
    ContentExtractionResponse as ContentExtractionResponse,
)
from numind.models.content_project_response import (
    ContentProjectResponse as ContentProjectResponse,
)
from numind.models.content_project_settings_response import (
    ContentProjectSettingsResponse as ContentProjectSettingsResponse,
)
from numind.models.content_project_settings_response_image_width import (
    ContentProjectSettingsResponseImageWidth as ContentProjectSettingsResponseImageWidth,
)
from numind.models.content_project_settings_response_rasterization_dpi import (
    ContentProjectSettingsResponseRasterizationDPI as ContentProjectSettingsResponseRasterizationDPI,
)
from numind.models.content_project_settings_response_top_k import (
    ContentProjectSettingsResponseTopK as ContentProjectSettingsResponseTopK,
)
from numind.models.content_settings_patch import (
    ContentSettingsPatch as ContentSettingsPatch,
)
from numind.models.convert_request import ConvertRequest as ConvertRequest
from numind.models.create_content_project_request import (
    CreateContentProjectRequest as CreateContentProjectRequest,
)
from numind.models.create_or_update_structured_example_request import (
    CreateOrUpdateStructuredExampleRequest as CreateOrUpdateStructuredExampleRequest,
)
from numind.models.create_structured_project_request import (
    CreateStructuredProjectRequest as CreateStructuredProjectRequest,
)
from numind.models.discarded_localization_item import (
    DiscardedLocalizationItem as DiscardedLocalizationItem,
)
from numind.models.document_info import DocumentInfo as DocumentInfo
from numind.models.document_response import DocumentResponse as DocumentResponse
from numind.models.error import Error as Error
from numind.models.file_confidence_parameters import (
    FileConfidenceParameters as FileConfidenceParameters,
)
from numind.models.file_response import FileResponse as FileResponse
from numind.models.health_response import HealthResponse as HealthResponse
from numind.models.image_info import ImageInfo as ImageInfo
from numind.models.import_project_response import (
    ImportProjectResponse as ImportProjectResponse,
)
from numind.models.inference_status import InferenceStatus as InferenceStatus
from numind.models.inference_status_response import (
    InferenceStatusResponse as InferenceStatusResponse,
)
from numind.models.inference_validation_error import (
    InferenceValidationError as InferenceValidationError,
)
from numind.models.information_response import (
    InformationResponse as InformationResponse,
)
from numind.models.invalid_information import InvalidInformation as InvalidInformation
from numind.models.job_id_response import JobIdResponse as JobIdResponse
from numind.models.job_report_response import JobReportResponse as JobReportResponse
from numind.models.job_status_response import JobStatusResponse as JobStatusResponse
from numind.models.localization_parameters import (
    LocalizationParameters as LocalizationParameters,
)
from numind.models.localization_response import (
    LocalizationResponse as LocalizationResponse,
)
from numind.models.localization_settings import (
    LocalizationSettings as LocalizationSettings,
)
from numind.models.localization_value import LocalizationValue as LocalizationValue
from numind.models.paginated_response_t import PaginatedResponseT as PaginatedResponseT
from numind.models.post_processing_error_response import (
    PostProcessingErrorResponse as PostProcessingErrorResponse,
)
from numind.models.post_processing_repair_response import (
    PostProcessingRepairResponse as PostProcessingRepairResponse,
)
from numind.models.post_processing_report_response import (
    PostProcessingReportResponse as PostProcessingReportResponse,
)
from numind.models.reference_project_response import (
    ReferenceProjectResponse as ReferenceProjectResponse,
)
from numind.models.service_status import ServiceStatus as ServiceStatus
from numind.models.structured import Structured as Structured
from numind.models.structured_example_response import (
    StructuredExampleResponse as StructuredExampleResponse,
)
from numind.models.structured_extraction_response import (
    StructuredExtractionResponse as StructuredExtractionResponse,
)
from numind.models.structured_inference_example import (
    StructuredInferenceExample as StructuredInferenceExample,
)
from numind.models.structured_project_response import (
    StructuredProjectResponse as StructuredProjectResponse,
)
from numind.models.structured_project_settings_response import (
    StructuredProjectSettingsResponse as StructuredProjectSettingsResponse,
)
from numind.models.structured_settings_patch import (
    StructuredSettingsPatch as StructuredSettingsPatch,
)
from numind.models.template_request import TemplateRequest as TemplateRequest
from numind.models.template_response import TemplateResponse as TemplateResponse
from numind.models.text_info import TextInfo as TextInfo
from numind.models.text_request import TextRequest as TextRequest
from numind.models.update_content_project_request import (
    UpdateContentProjectRequest as UpdateContentProjectRequest,
)
from numind.models.update_structured_project_request import (
    UpdateStructuredProjectRequest as UpdateStructuredProjectRequest,
)
from numind.models.valid_information import ValidInformation as ValidInformation
from numind.models.version_response import VersionResponse as VersionResponse
