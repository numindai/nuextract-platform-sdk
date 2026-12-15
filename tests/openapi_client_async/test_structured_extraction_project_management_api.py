"""
NuExtract Platform

 NB: you can also interact with this API via the [Python SDK](https://github.com/numindai/nuextract-platform-sdk).  ## Extracting Information from Documents  Once your structured extraction project is ready, submit a document to the endpoint:  `https://nuextract.ai/api/structured-extraction/{structuredProjectId}/jobs`  To use it, you need:  - To create an API key in the [Account section](https://nuextract.ai/app/user?content=api) - To replace `{structuredProjectId}` by the project ID found in the API tab of the structured extraction project  This endpoint creates an asynchronous extraction job. Use the returned `jobId` to retrieve the result from:  `https://nuextract.ai/api/structured-extraction/jobs/{structuredExtractionJobId}`  You can test your extraction endpoint in your terminal using this command-line example with curl (make sure that you replace values of `STRUCTURED_PROJECT_ID` and `NUEXTRACT_API_KEY`):  ```bash NUEXTRACT_API_KEY=\"_your_api_key_here_\"; \\ STRUCTURED_PROJECT_ID=\"a24fd84a-44ab-4fd4-95a9-bebd46e4768b\"; \\ JOB_ID=$(curl \"https://nuextract.ai/api/structured-extraction/${STRUCTURED_PROJECT_ID}/jobs\" \\   -X POST \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" \\   -F \"file=@${FILE_NAME}\" | jq -r '.jobId')  curl \"https://nuextract.ai/api/structured-extraction/jobs/${JOB_ID}\" \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" ```  You can also use the [Python SDK](https://github.com/numindai/nuextract-platform-sdk#documentation), by replacing the `project_id`, `api_key` and request values in the following code:  ```python import asyncio from numind import NuMindAsync  client = NuMindAsync(api_key=api_key) requests = [{}]  async def main():     return [         await client.extract_structured_data(project_id, **request_kwargs)         for request_kwargs in requests     ]  responses = asyncio.run(main()) ```  ## Using the Platform via API  Everything you can do on the web platform can be done via API -  check the [user guide](https://www.notion.so/User-Guide-17c16b1df8c580d3a579ebfb24ddbea7?pvs=21) to learn about how the platform works.  This can be useful to create projects automatically, or to make your production more robust for example.  ### Main resources  - **Structured Extraction Project** - user project for structured extraction, identified by `structuredProjectId` - **Content Extraction Project** - user project for content extraction, identified by `contentProjectId` - **File** - uploaded file,  identified by `fileId`, stored up to two weeks if not tied to an **Example** - **Document** - internal representation of a document, identified by `documentId`, created from a File, stored up to two weeks if not tied to an Example - **Example** - document-extraction pair given to teach NuExtract, identified by `structuredExampleId`, created from a Document - **Job** - asynchronous extraction task, identified by `structuredExtractionJobId`  ### Most common API operations  #### Structured extraction  - Creating a **Structured Extraction Project** via `POST /api/structured-extraction` - Changing the template of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}` - Changing settings of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a structured extraction **Job** via `POST /api/structured-extraction/{structuredProjectId}/jobs` - Reading a structured extraction **Job** result via `GET /api/structured-extraction/jobs/{structuredExtractionJobId}` - Starting a localization **Job** from a completed structured extraction via `POST /api/localization/jobs/from-extraction/{sourceJobId}` - Starting a localization **Job** from a document and extraction JSON via `POST /api/localization/jobs/document/{documentId}` - Starting a localization **Job** from an uploaded file and extraction JSON via multipart `POST /api/localization/jobs` - Reading localization via `GET /api/localization/jobs/{localizationJobId}` (check progress with `GET /api/jobs/{localizationJobId}/status`) - Starting a confidence scoring **Job** from a completed structured extraction via `POST /api/confidence-scoring/jobs/from-extraction/{sourceJobId}` - Starting a confidence scoring **Job** from a document, template and extraction JSON via `POST /api/confidence-scoring/jobs/document/{documentId}` - Starting a confidence scoring **Job** from an uploaded file, template and extraction JSON via multipart `POST /api/confidence-scoring/jobs` - Reading confidence scores via `GET /api/confidence-scoring/jobs/{confidenceJobId}` (check progress with `GET /api/jobs/{confidenceJobId}/status`) - Adding an **Example** to a **Structured Extraction Project** via `POST /api/structured-extraction/{structuredProjectId}/examples`  #### Content extraction  - Creating a **Content Extraction Project** via `POST /api/content-extraction` - Changing settings of a **Content Extraction Project** via `PATCH /api/content-extraction/{contentProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a content extraction **Job** via `POST /api/content-extraction/jobs` - Reading a content extraction **Job** result via `GET /api/content-extraction/jobs/{contentExtractionJobId}`  ## Testing with a temporary authorization  This documentation allows you to directly test the API. From the [platform API reference](https://nuextract.ai/doc), requests use your session automatically. Otherwise, click on \"Authorize\", then on \"Authorize\" under `oauth2Auth`, and sign in. You can then open an API endpoint, e.g. `POST /api/structured-extraction/{structuredProjectId}/jobs`, press “Try it out”, fill out the body, and press “Execute” to start a job.

The version of the OpenAPI document:
Generated by OpenAPI Generator (https://openapi-generator.tech)

Do not edit the class manually.
"""  # noqa: E501

import unittest

from numind.openapi_client_async.api.structured_extraction_project_management_api import (
    StructuredExtractionProjectManagementApi,
)


class TestStructuredExtractionProjectManagementApi(unittest.IsolatedAsyncioTestCase):
    """StructuredExtractionProjectManagementApi unit test stubs"""

    async def asyncSetUp(self) -> None:
        self.api = StructuredExtractionProjectManagementApi()

    async def asyncTearDown(self) -> None:
        await self.api.api_client.close()

    async def test_delete_api_structured_extraction_structuredprojectid(self) -> None:
        """Test case for delete_api_structured_extraction_structuredprojectid"""

    async def test_get_api_structured_extraction(self) -> None:
        """Test case for get_api_structured_extraction"""

    async def test_get_api_structured_extraction_reference_projects(self) -> None:
        """Test case for get_api_structured_extraction_reference_projects"""

    async def test_get_api_structured_extraction_structuredprojectid(self) -> None:
        """Test case for get_api_structured_extraction_structuredprojectid"""

    async def test_patch_api_structured_extraction_structuredprojectid(self) -> None:
        """Test case for patch_api_structured_extraction_structuredprojectid"""

    async def test_patch_api_structured_extraction_structuredprojectid_settings(
        self,
    ) -> None:
        """Test case for patch_api_structured_extraction_structuredprojectid_settings"""

    async def test_post_api_structured_extraction(self) -> None:
        """Test case for post_api_structured_extraction"""

    async def test_post_api_structured_extraction_structuredprojectid_duplicate(
        self,
    ) -> None:
        """Test case for post_api_structured_extraction_structuredprojectid_duplicate"""

    async def test_post_api_structured_extraction_structuredprojectid_lock(
        self,
    ) -> None:
        """Test case for post_api_structured_extraction_structuredprojectid_lock"""

    async def test_post_api_structured_extraction_structuredprojectid_reset_settings(
        self,
    ) -> None:
        """Test case for post_api_structured_extraction_structuredprojectid_reset_settings"""

    async def test_post_api_structured_extraction_structuredprojectid_share(
        self,
    ) -> None:
        """Test case for post_api_structured_extraction_structuredprojectid_share"""

    async def test_post_api_structured_extraction_structuredprojectid_unlock(
        self,
    ) -> None:
        """Test case for post_api_structured_extraction_structuredprojectid_unlock"""

    async def test_post_api_structured_extraction_structuredprojectid_unshare(
        self,
    ) -> None:
        """Test case for post_api_structured_extraction_structuredprojectid_unshare"""


if __name__ == "__main__":
    unittest.main()
