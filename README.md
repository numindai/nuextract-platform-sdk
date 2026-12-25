# NuMind SDK

Python SDK to interact with NuMind's [**NuExtract**](https://nuextract.ai) model.
NuExtract performs these four tasks:

- **structured extraction**: extraction structured information from documents, formatted into parsable JSONs.
- **information localization**: retrieve the bounding boxes of extracted structured information.
- **confidence scoring**: predicting confidence scores for each extracted structured information.
- **content extraction**: converting documents into unstructured Markdown format (with HTML tables) for RAG applications.

## Installation

```sh
pip install numind
```

## Usage and code examples

### Create a client

You must first get an API key on the [NuExtract platform](https://nuextract.ai/app/user?content=api).

```python
import os
from numind import NuMind

# Create a client object to interact with the API
# Providing the `api_key` is not required if the `NUMIND_API_KEY` environment variable
# is already set.
client = NuMind(api_key=os.environ["NUMIND_API_KEY"])
```

You can create an **async** client by using the `NuMindAsync` class.
The methods and their usages are the same as for the sync `NuMind` client.

### Extract structured data

If you want to extract structured information without a project, provide the template directly to `extract_structured_data`:

```python
template = {
    "destination": {
        "name": "verbatim-string",
        "zip_code": "string",
        "country": "country",
    },
    "accommodation": "verbatim-string",
    "activities": ["verbatim-string"],
    "duration": "duration",
}
input_file_path = Path("to", "file.pdf")
response = client.extract_structured_data(
    template=template,
    input_file=input_file_path,
)
print(response.result)
```

```json
{
    "destination": {
        "name": "Tahiti",
        "zip_code": "98730",
        "country": "FR"
    },
    "accommodation": "overwater bungalow in Bora Bora",
    "activities": [
        "snorkeling",
        "paddleboarding",
        "basking",
        "explore lush rainforests, hidden waterfalls, and the rich Polynesian culture"
    ],
    "duration": null
}
```

### Create a good template

NuExtract uses JSON extraction templates which specify the information to retrieve and their types:

* **string**: a text, whose value can be abstract, i.e. totally free and can be deduced from calculations, reasoning, external knowledge;
* **verbatim-string**: a purely extractive text whose value must be present in the document. Some flexibility might be allowed on the formatting, e.g. new lines and escaped characters (e.g. `\n`) in a documents might be represented with a space;
* **integer**: an integer number;
* **number**: any number, that may be a floating point number or an integer;
* **boolean**: a boolean whose value should be either true or false;
* **date-time**: a date or time whose value should follow the ISO 8601 standard (`YYYY-MM-DDThh:mm:ss`). It may feature "reduced" accuracy, i.e. omitting certain date or time components not useful in specific cases. For examples, if the extracted value is a date, `YYYY-MM-DD` is a valid value format. The same applies to times with the `hh:mm:ss` format (without omitting the leading `T` symbol). Additionally, the "least significant" component might be omitted if it is not required or specified. For example, a specific month and year can be specified as `YYYY-MM` while omitting the day component `DD`. A specific hour can be specified as `hh` while omitting the minutes and seconds components. When combining dates and time, only the least significant time components can be omitted, e.g. `YYYY-MM-DDThh:mm` which is omitting the seconds.

Additionally, the value of a field can be:

* a **nested dictionary**, i.e. another branch, describing elements associated to their parent node (key);
* an **array** of items of the form `["type"]`, whose values are elements of a given "type", which can also be a dictionary of unspecified depth;
* an **enum**, i.e. a list of elements to choose from of the form `["choice1", "choice2", ...]`. For values of this type, just set the value of the item to choose, e.g. "choice1", and do not set the value as an array containing the item such as `["choice1"]`;
* a **multi-enum**, i.e. a list from which multiple elements can be picked, of the form `[["choice1", "choice2", ...]]` (double square brackets).

### Converting JSON schema / Pydantic models to NuExtract template

The SDK offers a method to convert JSON schemas to NuExtract templates:

```Python
from typing import Literal

from pydantic import Field, BaseModel
from numind.nuextract_utils import convert_json_schema_to_nuextract_template


class HotelBooking(BaseModel):
    city: str
    check_in_date: str = Field(description="date")
    check_out_date: str = Field(description="date")
    number_of_guests: int
    room_type: Literal["single", "double", "suite"]


conversion = convert_json_schema_to_nuextract_template(
    HotelBooking.model_json_schema(),
)
template = conversion["template"]
annotations = conversion["annotations"]
incompatibilities = conversion["incompatibilities"]

# {'check_in_date': 'date', 'check_out_date': 'date', 'city': 'string', 'number_of_guests': 'integer', 'room_type': ['single', 'double', 'suite']}
```

When an `instance` is provided, `instance_status` reports whether it is valid for
both the source JSON Schema and converted template. `adapted_instance` contains the
original value or a deterministically corrected value only when it is valid for both;
otherwise it is `None`, and `incompatibilities` identifies the affected locations.

### Inferring a template

Template generation is asynchronous. Submit a natural-language description, poll the job status, and retrieve the generated template once complete.

```python
import time

from numind.models import TemplateRequest

description = "Create a template that extracts key information from an order confirmation email. The template should be able to pull details like the order ID, customer ID, date and time of the order, status, total amount, currency, item details (product ID, quantity, and unit price), shipping address, any customer requests or delivery preferences, and the estimated delivery date."
job_id = client.post_api_template_generation_jobs_text(
    TemplateRequest(description=description)
).job_id

job_status = client.get_api_jobs_jobid_status(job_id)
while job_status.completed_at is None:
    time.sleep(4)
    job_status = client.get_api_jobs_jobid_status(job_id)
if job_status.status != "completed":
    raise RuntimeError(f"Template generation failed with status {job_status.status}")

template = client.get_api_template_generation_jobs_templatejobid(job_id).result
```

### Create a project

A project allows to define an information extraction task from a template and examples.

```python
from numind.models import CreateStructuredProjectRequest

project_id = client.post_api_structured_extraction(
    CreateStructuredProjectRequest(
        name="vacation",
        description="Extraction of locations and activities",
        template=template,
        instructions="",
    )
).id
```

The `project_id` can also be found in the "API" tab of a project on the NuExtract website.

### Add examples to a project to teach NuExtract via ICL (In-Context Learning)

```python
from pathlib import Path

# Prepare examples, here a text and a file
example_1_input = "This is a text example"
example_1_expected_output = {
    "destination": {"name": None, "zip_code": None, "country": None}
}
example_2_input = Path("example_2.odt")
example_2_expected_output = {
    "destination": {"name": None, "zip_code": None, "country": None}
}
examples = [
    (example_1_input, example_1_expected_output),
    (example_2_input, example_2_expected_output),
]

# Add the examples to the project
client.add_examples_to_structured_extraction_project(project_id, examples)
```

### Convert a document to a RAG-ready Markdown

```python
from pathlib import Path

file_path = Path("document.pdf")
response = client.extract_content(file_path, job_status_polling_delay=2.0)
print(response.result)
```

`extract_structured_data` and `extract_content` poll job status every four seconds by
default. Use `job_status_polling_delay` to select a different interval in seconds.
Failed jobs raise `RuntimeError` by default. Set `raise_on_job_fail=False` to return a
`FailedJobStatusResponse` containing the complete job status and its failure reason.

# Documentation

### Extracting Information from Documents

Once your structured extraction project is ready, submit a document to the endpoint:

`https://nuextract.ai/api/structured-extraction/{structuredProjectId}/jobs`

To use it, you need:

- To create an API key in the [Account section](https://nuextract.ai/app/user?content=api)
- To replace `{structuredProjectId}` by the project ID found in the API tab of the structured extraction project

This endpoint creates an asynchronous extraction job. Use the returned `jobId` to retrieve the result from:

`https://nuextract.ai/api/structured-extraction/jobs/{structuredExtractionJobId}`

You can test your extraction endpoint in your terminal using this command-line example with curl (make sure that you replace values of `STRUCTURED_PROJECT_ID` and `NUEXTRACT_API_KEY`):

```bash
NUEXTRACT_API_KEY=\"_your_api_key_here_\"; \\
STRUCTURED_PROJECT_ID=\"a24fd84a-44ab-4fd4-95a9-bebd46e4768b\"; \\
JOB_ID=$(curl \"https://nuextract.ai/api/structured-extraction/${STRUCTURED_PROJECT_ID}/jobs\" \\
  -X POST \\
  -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" \\
  -F \"file=@${FILE_NAME}\" | jq -r '.jobId')

curl \"https://nuextract.ai/api/structured-extraction/jobs/${JOB_ID}\" \\
  -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\"
```

You can also use the [Python SDK](https://github.com/numindai/nuextract-platform-sdk#documentation), by replacing the
`project_id`, `api_key` and request values in the following code:

```python
import asyncio
from numind import NuMindAsync

client = NuMindAsync(api_key=api_key)
requests = [{}]


async def main():
    return [
        await client.extract_structured_data(project_id, **request_kwargs)
        for request_kwargs in requests
    ]


responses = asyncio.run(main())
```

### Using the Platform via API

Everything you can do on the web platform can be done via API -
 check the [user guide](https://www.notion.so/User-Guide-17c16b1df8c580d3a579ebfb24ddbea7?pvs=21) to learn about how the platform works.
 This can be useful to create projects automatically, or to make your production more robust for example.

#### Main resources

- **Structured Extraction Project** - user project for structured extraction, identified by `structuredProjectId`
- **Content Extraction Project** - user project for content extraction, identified by `contentProjectId`
- **File** - uploaded file,  identified by `fileId`, stored up to two weeks if not tied to an **Example**
- **Document** - internal representation of a document, identified by `documentId`, created from a File, stored up to two weeks if not tied to an Example
- **Example** - document-extraction pair given to teach NuExtract, identified by `structuredExampleId`, created from a Document
- **Job** - asynchronous extraction task, identified by `structuredExtractionJobId`

#### Most common API operations

##### Structured extraction

- Creating a **Structured Extraction Project** via `POST /api/structured-extraction`
- Changing the template of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}`
- Changing settings of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}/settings`
- Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage)
- Starting a structured extraction **Job** via `POST /api/structured-extraction/{structuredProjectId}/jobs`
- Reading a structured extraction **Job** result via `GET /api/structured-extraction/jobs/{structuredExtractionJobId}`
- Starting a localization **Job** from a completed structured extraction via `POST /api/localization/jobs/from-extraction/{sourceJobId}`
- Starting a localization **Job** from a document and extraction JSON via `POST /api/localization/jobs/document/{documentId}`
- Starting a localization **Job** from an uploaded file and extraction JSON via multipart `POST /api/localization/jobs`
- Reading localization via `GET /api/localization/jobs/{localizationJobId}` (check progress with `GET /api/jobs/{localizationJobId}/status`)
- Starting a confidence scoring **Job** from a completed structured extraction via `POST /api/confidence-scoring/jobs/from-extraction/{sourceJobId}`
- Starting a confidence scoring **Job** from a document, template and extraction JSON via `POST /api/confidence-scoring/jobs/document/{documentId}`
- Starting a confidence scoring **Job** from an uploaded file, template and extraction JSON via multipart `POST /api/confidence-scoring/jobs`
- Reading confidence scores via `GET /api/confidence-scoring/jobs/{confidenceJobId}` (check progress with `GET /api/jobs/{confidenceJobId}/status`)
- Adding an **Example** to a **Structured Extraction Project** via `POST /api/structured-extraction/{structuredProjectId}/examples`

##### Content extraction

- Creating a **Content Extraction Project** via `POST /api/content-extraction`
- Changing settings of a **Content Extraction Project** via `PATCH /api/content-extraction/{contentProjectId}/settings`
- Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage)
- Starting a content extraction **Job** via `POST /api/content-extraction/jobs`
- Reading a content extraction **Job** result via `GET /api/content-extraction/jobs/{contentExtractionJobId}`

This Python package is automatically generated by the [OpenAPI Generator](https://openapi-generator.tech) project:

- API version: 
- Package version: 1.0.0
- Generator version: 7.29.0
- Build package: org.openapitools.codegen.languages.PythonClientCodegen

### Documentation for API Endpoints

All URIs are relative to *https://nuextract.ai*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*ConfidenceScoringApi* | [**get_api_confidence_scoring_jobs_confidencejobid**](docs/ConfidenceScoringApi.md#get_api_confidence_scoring_jobs_confidencejobid) | **GET** /api/confidence-scoring/jobs/{confidenceJobId} | 
*ConfidenceScoringApi* | [**post_api_confidence_scoring_jobs**](docs/ConfidenceScoringApi.md#post_api_confidence_scoring_jobs) | **POST** /api/confidence-scoring/jobs | 
*ContentExtractionApi* | [**get_api_content_extraction_jobs_contentextractionjobid**](docs/ContentExtractionApi.md#get_api_content_extraction_jobs_contentextractionjobid) | **GET** /api/content-extraction/jobs/{contentExtractionJobId} | 
*ContentExtractionApi* | [**post_api_content_extraction_jobs**](docs/ContentExtractionApi.md#post_api_content_extraction_jobs) | **POST** /api/content-extraction/jobs | 
*ContentExtractionProjectManagementApi* | [**delete_api_content_extraction_contentprojectid**](docs/ContentExtractionProjectManagementApi.md#delete_api_content_extraction_contentprojectid) | **DELETE** /api/content-extraction/{contentProjectId} | 
*ContentExtractionProjectManagementApi* | [**get_api_content_extraction**](docs/ContentExtractionProjectManagementApi.md#get_api_content_extraction) | **GET** /api/content-extraction | 
*ContentExtractionProjectManagementApi* | [**patch_api_content_extraction_contentprojectid**](docs/ContentExtractionProjectManagementApi.md#patch_api_content_extraction_contentprojectid) | **PATCH** /api/content-extraction/{contentProjectId} | 
*ContentExtractionProjectManagementApi* | [**patch_api_content_extraction_contentprojectid_settings**](docs/ContentExtractionProjectManagementApi.md#patch_api_content_extraction_contentprojectid_settings) | **PATCH** /api/content-extraction/{contentProjectId}/settings | 
*ContentExtractionProjectManagementApi* | [**post_api_content_extraction**](docs/ContentExtractionProjectManagementApi.md#post_api_content_extraction) | **POST** /api/content-extraction | 
*ContentExtractionProjectManagementApi* | [**post_api_content_extraction_contentprojectid_reset_settings**](docs/ContentExtractionProjectManagementApi.md#post_api_content_extraction_contentprojectid_reset_settings) | **POST** /api/content-extraction/{contentProjectId}/reset-settings | 
*DefaultApi* | [**get_api_debug_status_code**](docs/DefaultApi.md#get_api_debug_status_code) | **GET** /api/debug/status/{code} | 
*DefaultApi* | [**get_api_health**](docs/DefaultApi.md#get_api_health) | **GET** /api/health | 
*DefaultApi* | [**get_api_inference_status**](docs/DefaultApi.md#get_api_inference_status) | **GET** /api/inference-status | 
*DefaultApi* | [**get_api_ping**](docs/DefaultApi.md#get_api_ping) | **GET** /api/ping | 
*DefaultApi* | [**get_api_version**](docs/DefaultApi.md#get_api_version) | **GET** /api/version | 
*DocumentsApi* | [**get_api_documents_documentid**](docs/DocumentsApi.md#get_api_documents_documentid) | **GET** /api/documents/{documentId} | 
*DocumentsApi* | [**get_api_documents_documentid_parts_partindex_image**](docs/DocumentsApi.md#get_api_documents_documentid_parts_partindex_image) | **GET** /api/documents/{documentId}/parts/{partIndex}/image | 
*DocumentsApi* | [**post_api_documents_documentid_new_owner**](docs/DocumentsApi.md#post_api_documents_documentid_new_owner) | **POST** /api/documents/{documentId}/new-owner | 
*DocumentsApi* | [**post_api_documents_text**](docs/DocumentsApi.md#post_api_documents_text) | **POST** /api/documents/text | 
*FilesApi* | [**get_api_files_fileid**](docs/FilesApi.md#get_api_files_fileid) | **GET** /api/files/{fileId} | 
*FilesApi* | [**get_api_files_fileid_content**](docs/FilesApi.md#get_api_files_fileid_content) | **GET** /api/files/{fileId}/content | 
*FilesApi* | [**post_api_files**](docs/FilesApi.md#post_api_files) | **POST** /api/files | 
*FilesApi* | [**post_api_files_fileid_convert_to_document**](docs/FilesApi.md#post_api_files_fileid_convert_to_document) | **POST** /api/files/{fileId}/convert-to-document | 
*InferenceApi* | [**post_api_confidence_scoring_jobs_document_documentid**](docs/InferenceApi.md#post_api_confidence_scoring_jobs_document_documentid) | **POST** /api/confidence-scoring/jobs/document/{documentId} | 
*InferenceApi* | [**post_api_confidence_scoring_jobs_from_extraction_sourcejobid**](docs/InferenceApi.md#post_api_confidence_scoring_jobs_from_extraction_sourcejobid) | **POST** /api/confidence-scoring/jobs/from-extraction/{sourceJobId} | 
*InferenceApi* | [**post_api_content_extraction_contentprojectid_jobs_document_documentid**](docs/InferenceApi.md#post_api_content_extraction_contentprojectid_jobs_document_documentid) | **POST** /api/content-extraction/{contentProjectId}/jobs/document/{documentId} | 
*InferenceApi* | [**post_api_localization_jobs_document_documentid**](docs/InferenceApi.md#post_api_localization_jobs_document_documentid) | **POST** /api/localization/jobs/document/{documentId} | 
*InferenceApi* | [**post_api_localization_jobs_from_extraction_sourcejobid**](docs/InferenceApi.md#post_api_localization_jobs_from_extraction_sourcejobid) | **POST** /api/localization/jobs/from-extraction/{sourceJobId} | 
*InferenceApi* | [**post_api_structured_extraction_structuredprojectid_jobs_document_documentid**](docs/InferenceApi.md#post_api_structured_extraction_structuredprojectid_jobs_document_documentid) | **POST** /api/structured-extraction/{structuredProjectId}/jobs/document/{documentId} | 
*InferenceApi* | [**post_api_template_generation_jobs_document_documentid**](docs/InferenceApi.md#post_api_template_generation_jobs_document_documentid) | **POST** /api/template-generation/jobs/document/{documentId} | 
*JobsApi* | [**get_api_jobs**](docs/JobsApi.md#get_api_jobs) | **GET** /api/jobs | 
*JobsApi* | [**get_api_jobs_jobid_reports**](docs/JobsApi.md#get_api_jobs_jobid_reports) | **GET** /api/jobs/{jobId}/reports | 
*JobsApi* | [**get_api_jobs_jobid_status**](docs/JobsApi.md#get_api_jobs_jobid_status) | **GET** /api/jobs/{jobId}/status | 
*JobsApi* | [**get_api_jobs_jobid_stream**](docs/JobsApi.md#get_api_jobs_jobid_stream) | **GET** /api/jobs/{jobId}/stream | 
*JobsApi* | [**post_api_jobs_jobid_cancel**](docs/JobsApi.md#post_api_jobs_jobid_cancel) | **POST** /api/jobs/{jobId}/cancel | 
*LocalizationApi* | [**get_api_localization_jobs_localizationjobid**](docs/LocalizationApi.md#get_api_localization_jobs_localizationjobid) | **GET** /api/localization/jobs/{localizationJobId} | 
*LocalizationApi* | [**post_api_localization_jobs**](docs/LocalizationApi.md#post_api_localization_jobs) | **POST** /api/localization/jobs | 
*ProjectImportExportApi* | [**get_api_extraction_export_jobs_jobid_download**](docs/ProjectImportExportApi.md#get_api_extraction_export_jobs_jobid_download) | **GET** /api/extraction/export/jobs/{jobId}/download | 
*ProjectImportExportApi* | [**get_api_extraction_projectkind_projectid_export**](docs/ProjectImportExportApi.md#get_api_extraction_projectkind_projectid_export) | **GET** /api/extraction/{projectKind}/{projectId}/export | 
*ProjectImportExportApi* | [**post_api_extraction_import**](docs/ProjectImportExportApi.md#post_api_extraction_import) | **POST** /api/extraction/import | 
*ProjectImportExportApi* | [**post_api_extraction_import_jobs**](docs/ProjectImportExportApi.md#post_api_extraction_import_jobs) | **POST** /api/extraction/import/jobs | 
*ProjectImportExportApi* | [**post_api_extraction_projectkind_projectid_export_jobs**](docs/ProjectImportExportApi.md#post_api_extraction_projectkind_projectid_export_jobs) | **POST** /api/extraction/{projectKind}/{projectId}/export/jobs | 
*StructuredDataExtractionApi* | [**get_api_structured_extraction_jobs_structuredextractionjobid**](docs/StructuredDataExtractionApi.md#get_api_structured_extraction_jobs_structuredextractionjobid) | **GET** /api/structured-extraction/jobs/{structuredExtractionJobId} | 
*StructuredDataExtractionApi* | [**post_api_structured_extraction_jobs**](docs/StructuredDataExtractionApi.md#post_api_structured_extraction_jobs) | **POST** /api/structured-extraction/jobs | 
*StructuredDataExtractionApi* | [**post_api_structured_extraction_structuredprojectid_jobs**](docs/StructuredDataExtractionApi.md#post_api_structured_extraction_structuredprojectid_jobs) | **POST** /api/structured-extraction/{structuredProjectId}/jobs | 
*StructuredDataExtractionApi* | [**post_api_structured_extraction_structuredprojectid_jobs_text**](docs/StructuredDataExtractionApi.md#post_api_structured_extraction_structuredprojectid_jobs_text) | **POST** /api/structured-extraction/{structuredProjectId}/jobs/text | 
*StructuredExtractionExamplesApi* | [**delete_api_structured_extraction_structuredprojectid_examples_structuredexampleid**](docs/StructuredExtractionExamplesApi.md#delete_api_structured_extraction_structuredprojectid_examples_structuredexampleid) | **DELETE** /api/structured-extraction/{structuredProjectId}/examples/{structuredExampleId} | 
*StructuredExtractionExamplesApi* | [**get_api_structured_extraction_structuredprojectid_examples**](docs/StructuredExtractionExamplesApi.md#get_api_structured_extraction_structuredprojectid_examples) | **GET** /api/structured-extraction/{structuredProjectId}/examples | 
*StructuredExtractionExamplesApi* | [**get_api_structured_extraction_structuredprojectid_examples_structuredexampleid**](docs/StructuredExtractionExamplesApi.md#get_api_structured_extraction_structuredprojectid_examples_structuredexampleid) | **GET** /api/structured-extraction/{structuredProjectId}/examples/{structuredExampleId} | 
*StructuredExtractionExamplesApi* | [**post_api_structured_extraction_structuredprojectid_examples**](docs/StructuredExtractionExamplesApi.md#post_api_structured_extraction_structuredprojectid_examples) | **POST** /api/structured-extraction/{structuredProjectId}/examples | 
*StructuredExtractionExamplesApi* | [**put_api_structured_extraction_structuredprojectid_examples_structuredexampleid**](docs/StructuredExtractionExamplesApi.md#put_api_structured_extraction_structuredprojectid_examples_structuredexampleid) | **PUT** /api/structured-extraction/{structuredProjectId}/examples/{structuredExampleId} | 
*StructuredExtractionProjectManagementApi* | [**delete_api_structured_extraction_structuredprojectid**](docs/StructuredExtractionProjectManagementApi.md#delete_api_structured_extraction_structuredprojectid) | **DELETE** /api/structured-extraction/{structuredProjectId} | 
*StructuredExtractionProjectManagementApi* | [**get_api_structured_extraction**](docs/StructuredExtractionProjectManagementApi.md#get_api_structured_extraction) | **GET** /api/structured-extraction | 
*StructuredExtractionProjectManagementApi* | [**get_api_structured_extraction_reference_projects**](docs/StructuredExtractionProjectManagementApi.md#get_api_structured_extraction_reference_projects) | **GET** /api/structured-extraction/reference-projects | 
*StructuredExtractionProjectManagementApi* | [**get_api_structured_extraction_structuredprojectid**](docs/StructuredExtractionProjectManagementApi.md#get_api_structured_extraction_structuredprojectid) | **GET** /api/structured-extraction/{structuredProjectId} | 
*StructuredExtractionProjectManagementApi* | [**patch_api_structured_extraction_structuredprojectid**](docs/StructuredExtractionProjectManagementApi.md#patch_api_structured_extraction_structuredprojectid) | **PATCH** /api/structured-extraction/{structuredProjectId} | 
*StructuredExtractionProjectManagementApi* | [**patch_api_structured_extraction_structuredprojectid_settings**](docs/StructuredExtractionProjectManagementApi.md#patch_api_structured_extraction_structuredprojectid_settings) | **PATCH** /api/structured-extraction/{structuredProjectId}/settings | 
*StructuredExtractionProjectManagementApi* | [**post_api_structured_extraction**](docs/StructuredExtractionProjectManagementApi.md#post_api_structured_extraction) | **POST** /api/structured-extraction | 
*StructuredExtractionProjectManagementApi* | [**post_api_structured_extraction_structuredprojectid_duplicate**](docs/StructuredExtractionProjectManagementApi.md#post_api_structured_extraction_structuredprojectid_duplicate) | **POST** /api/structured-extraction/{structuredProjectId}/duplicate | 
*StructuredExtractionProjectManagementApi* | [**post_api_structured_extraction_structuredprojectid_lock**](docs/StructuredExtractionProjectManagementApi.md#post_api_structured_extraction_structuredprojectid_lock) | **POST** /api/structured-extraction/{structuredProjectId}/lock | 
*StructuredExtractionProjectManagementApi* | [**post_api_structured_extraction_structuredprojectid_reset_settings**](docs/StructuredExtractionProjectManagementApi.md#post_api_structured_extraction_structuredprojectid_reset_settings) | **POST** /api/structured-extraction/{structuredProjectId}/reset-settings | 
*StructuredExtractionProjectManagementApi* | [**post_api_structured_extraction_structuredprojectid_share**](docs/StructuredExtractionProjectManagementApi.md#post_api_structured_extraction_structuredprojectid_share) | **POST** /api/structured-extraction/{structuredProjectId}/share | 
*StructuredExtractionProjectManagementApi* | [**post_api_structured_extraction_structuredprojectid_unlock**](docs/StructuredExtractionProjectManagementApi.md#post_api_structured_extraction_structuredprojectid_unlock) | **POST** /api/structured-extraction/{structuredProjectId}/unlock | 
*StructuredExtractionProjectManagementApi* | [**post_api_structured_extraction_structuredprojectid_unshare**](docs/StructuredExtractionProjectManagementApi.md#post_api_structured_extraction_structuredprojectid_unshare) | **POST** /api/structured-extraction/{structuredProjectId}/unshare | 
*TemplateGenerationApi* | [**get_api_template_generation_jobs_templatejobid**](docs/TemplateGenerationApi.md#get_api_template_generation_jobs_templatejobid) | **GET** /api/template-generation/jobs/{templateJobId} | 
*TemplateGenerationApi* | [**post_api_template_generation_jobs**](docs/TemplateGenerationApi.md#post_api_template_generation_jobs) | **POST** /api/template-generation/jobs | 
*TemplateGenerationApi* | [**post_api_template_generation_jobs_text**](docs/TemplateGenerationApi.md#post_api_template_generation_jobs_text) | **POST** /api/template-generation/jobs/text | 


### Documentation For Models

 - [BoundingBox](docs/BoundingBox.md)
 - [ConfidenceExample](docs/ConfidenceExample.md)
 - [ConfidenceParameters](docs/ConfidenceParameters.md)
 - [ConfidenceResponse](docs/ConfidenceResponse.md)
 - [ConfidenceSettings](docs/ConfidenceSettings.md)
 - [Content](docs/Content.md)
 - [ContentExtractionResponse](docs/ContentExtractionResponse.md)
 - [ContentProjectResponse](docs/ContentProjectResponse.md)
 - [ContentProjectSettingsResponse](docs/ContentProjectSettingsResponse.md)
 - [ContentProjectSettingsResponseImageWidth](docs/ContentProjectSettingsResponseImageWidth.md)
 - [ContentProjectSettingsResponseRasterizationDPI](docs/ContentProjectSettingsResponseRasterizationDPI.md)
 - [ContentProjectSettingsResponseTopK](docs/ContentProjectSettingsResponseTopK.md)
 - [ContentSettingsPatch](docs/ContentSettingsPatch.md)
 - [ConvertRequest](docs/ConvertRequest.md)
 - [CreateContentProjectRequest](docs/CreateContentProjectRequest.md)
 - [CreateOrUpdateStructuredExampleRequest](docs/CreateOrUpdateStructuredExampleRequest.md)
 - [CreateStructuredProjectRequest](docs/CreateStructuredProjectRequest.md)
 - [DiscardedLocalizationItem](docs/DiscardedLocalizationItem.md)
 - [DocumentInfo](docs/DocumentInfo.md)
 - [DocumentResponse](docs/DocumentResponse.md)
 - [Error](docs/Error.md)
 - [FileConfidenceParameters](docs/FileConfidenceParameters.md)
 - [FileResponse](docs/FileResponse.md)
 - [HealthResponse](docs/HealthResponse.md)
 - [ImageInfo](docs/ImageInfo.md)
 - [ImportProjectResponse](docs/ImportProjectResponse.md)
 - [InferenceStatus](docs/InferenceStatus.md)
 - [InferenceStatusResponse](docs/InferenceStatusResponse.md)
 - [InferenceValidationError](docs/InferenceValidationError.md)
 - [InformationResponse](docs/InformationResponse.md)
 - [InvalidInformation](docs/InvalidInformation.md)
 - [JobIdResponse](docs/JobIdResponse.md)
 - [JobReportResponse](docs/JobReportResponse.md)
 - [JobStatusResponse](docs/JobStatusResponse.md)
 - [LocalizationParameters](docs/LocalizationParameters.md)
 - [LocalizationResponse](docs/LocalizationResponse.md)
 - [LocalizationSettings](docs/LocalizationSettings.md)
 - [LocalizationValue](docs/LocalizationValue.md)
 - [PaginatedResponseT](docs/PaginatedResponseT.md)
 - [PostProcessingErrorResponse](docs/PostProcessingErrorResponse.md)
 - [PostProcessingRepairResponse](docs/PostProcessingRepairResponse.md)
 - [PostProcessingReportResponse](docs/PostProcessingReportResponse.md)
 - [ReferenceProjectResponse](docs/ReferenceProjectResponse.md)
 - [ServiceStatus](docs/ServiceStatus.md)
 - [Structured](docs/Structured.md)
 - [StructuredExampleResponse](docs/StructuredExampleResponse.md)
 - [StructuredExtractionResponse](docs/StructuredExtractionResponse.md)
 - [StructuredInferenceExample](docs/StructuredInferenceExample.md)
 - [StructuredProjectResponse](docs/StructuredProjectResponse.md)
 - [StructuredProjectSettingsResponse](docs/StructuredProjectSettingsResponse.md)
 - [StructuredSettingsPatch](docs/StructuredSettingsPatch.md)
 - [TemplateRequest](docs/TemplateRequest.md)
 - [TemplateResponse](docs/TemplateResponse.md)
 - [TextInfo](docs/TextInfo.md)
 - [TextRequest](docs/TextRequest.md)
 - [UpdateContentProjectRequest](docs/UpdateContentProjectRequest.md)
 - [UpdateStructuredProjectRequest](docs/UpdateStructuredProjectRequest.md)
 - [ValidInformation](docs/ValidInformation.md)
 - [VersionResponse](docs/VersionResponse.md)


<a id="documentation-for-authorization"></a>
### Documentation For Authorization


Authentication schemes defined for the API:
<a id="oauth2Auth"></a>
#### oauth2Auth

- **Type**: OAuth
- **Flow**: accessCode
- **Authorization URL**: https://users.numind.ai/realms/extract-platform/protocol/openid-connect/auth
- **Scopes**: 
 - **openid**: OpenID connect
 - **profile**: view profile
 - **email**: view email

