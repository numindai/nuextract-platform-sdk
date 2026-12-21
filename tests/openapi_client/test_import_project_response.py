"""
NuExtract Platform

 NB: you can also interact with this API via the [Python SDK](https://github.com/numindai/nuextract-platform-sdk).  ## Extracting Information from Documents  Once your structured extraction project is ready, submit a document to the endpoint:  `https://nuextract.ai/api/structured-extraction/{structuredProjectId}/jobs`  To use it, you need:  - To create an API key in the [Account section](https://nuextract.ai/app/user?content=api) - To replace `{structuredProjectId}` by the project ID found in the API tab of the structured extraction project  This endpoint creates an asynchronous extraction job. Use the returned `jobId` to retrieve the result from:  `https://nuextract.ai/api/structured-extraction/jobs/{structuredExtractionJobId}`  You can test your extraction endpoint in your terminal using this command-line example with curl (make sure that you replace values of `STRUCTURED_PROJECT_ID` and `NUEXTRACT_API_KEY`):  ```bash NUEXTRACT_API_KEY=\"_your_api_key_here_\"; \\ STRUCTURED_PROJECT_ID=\"a24fd84a-44ab-4fd4-95a9-bebd46e4768b\"; \\ JOB_ID=$(curl \"https://nuextract.ai/api/structured-extraction/${STRUCTURED_PROJECT_ID}/jobs\" \\   -X POST \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" \\   -F \"file=@${FILE_NAME}\" | jq -r '.jobId')  curl \"https://nuextract.ai/api/structured-extraction/jobs/${JOB_ID}\" \\   -H \"Authorization: Bearer ${NUEXTRACT_API_KEY}\" ```  You can also use the [Python SDK](https://github.com/numindai/nuextract-platform-sdk#documentation), by replacing the `project_id`, `api_key` and request values in the following code:  ```python import asyncio from numind import NuMindAsync  client = NuMindAsync(api_key=api_key) requests = [{}]  async def main():     return [         await client.extract_structured_data(project_id, **request_kwargs)         for request_kwargs in requests     ]  responses = asyncio.run(main()) ```  ## Using the Platform via API  Everything you can do on the web platform can be done via API -  check the [user guide](https://www.notion.so/User-Guide-17c16b1df8c580d3a579ebfb24ddbea7?pvs=21) to learn about how the platform works.  This can be useful to create projects automatically, or to make your production more robust for example.  ### Main resources  - **Structured Extraction Project** - user project for structured extraction, identified by `structuredProjectId` - **Content Extraction Project** - user project for content extraction, identified by `contentProjectId` - **File** - uploaded file,  identified by `fileId`, stored up to two weeks if not tied to an **Example** - **Document** - internal representation of a document, identified by `documentId`, created from a File, stored up to two weeks if not tied to an Example - **Example** - document-extraction pair given to teach NuExtract, identified by `structuredExampleId`, created from a Document - **Job** - asynchronous extraction task, identified by `structuredExtractionJobId`  ### Most common API operations  #### Structured extraction  - Creating a **Structured Extraction Project** via `POST /api/structured-extraction` - Changing the template of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}` - Changing settings of a **Structured Extraction Project** via `PATCH /api/structured-extraction/{structuredProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a structured extraction **Job** via `POST /api/structured-extraction/{structuredProjectId}/jobs` - Reading a structured extraction **Job** result via `GET /api/structured-extraction/jobs/{structuredExtractionJobId}` - Starting a localization **Job** from a completed structured extraction via `POST /api/localization/jobs/from-extraction/{sourceJobId}` - Starting a localization **Job** from a document and extraction JSON via `POST /api/localization/jobs/document/{documentId}` - Starting a localization **Job** from an uploaded file and extraction JSON via multipart `POST /api/localization/jobs` - Reading localization via `GET /api/localization/jobs/{localizationJobId}` (check progress with `GET /api/jobs/{localizationJobId}/status`) - Starting a confidence scoring **Job** from a completed structured extraction via `POST /api/confidence-scoring/jobs/from-extraction/{sourceJobId}` - Starting a confidence scoring **Job** from a document, template and extraction JSON via `POST /api/confidence-scoring/jobs/document/{documentId}` - Starting a confidence scoring **Job** from an uploaded file, template and extraction JSON via multipart `POST /api/confidence-scoring/jobs` - Reading confidence scores via `GET /api/confidence-scoring/jobs/{confidenceJobId}` (check progress with `GET /api/jobs/{confidenceJobId}/status`) - Adding an **Example** to a **Structured Extraction Project** via `POST /api/structured-extraction/{structuredProjectId}/examples`  #### Content extraction  - Creating a **Content Extraction Project** via `POST /api/content-extraction` - Changing settings of a **Content Extraction Project** via `PATCH /api/content-extraction/{contentProjectId}/settings` - Uploading a file to a **File** via `POST /api/files` (up to 2 weeks storage) - Starting a content extraction **Job** via `POST /api/content-extraction/jobs` - Reading a content extraction **Job** result via `GET /api/content-extraction/jobs/{contentExtractionJobId}`  ## Testing with a temporary authorization  This documentation allows you to directly test the API. From the [platform API reference](https://nuextract.ai/doc), requests use your session automatically. Otherwise, click on \"Authorize\", then on \"Authorize\" under `oauth2Auth`, and sign in. You can then open an API endpoint, e.g. `POST /api/structured-extraction/{structuredProjectId}/jobs`, press “Try it out”, fill out the body, and press “Execute” to start a job.

The version of the OpenAPI document:
Generated by OpenAPI Generator (https://openapi-generator.tech)

Do not edit the class manually.
"""  # noqa: E501

import unittest

from numind.models.import_project_response import ImportProjectResponse


class TestImportProjectResponse(unittest.TestCase):
    """ImportProjectResponse unit test stubs"""

    def setUp(self):
        pass

    def tearDown(self):
        pass

    def make_instance(self, include_optional) -> ImportProjectResponse:
        """
        Test ImportProjectResponse
        include_optional is a boolean, when False only required
        params are included, when True both required and
        optional params are included
        """
        # uncomment below to create an instance of `ImportProjectResponse`
        """
        model = ImportProjectResponse()
        if include_optional:
            return ImportProjectResponse(
                project = numind.models.structured_project_response.StructuredProjectResponse(
                    id = '', 
                    name = '', 
                    description = '', 
                    template = { }, 
                    instructions = '', 
                    owner_user = '', 
                    owner_organization = '', 
                    created_at = '', 
                    updated_at = '', 
                    lock_state = True, 
                    shared = True, 
                    settings = numind.models.structured_project_settings_response.StructuredProjectSettingsResponse(
                        temperature = 0.0, 
                        top_p = 0.5, 
                        top_k = null, 
                        rasterization_dpi = null, 
                        image_width = null, 
                        preferred_modality = '', 
                        max_output_tokens = '', 
                        max_example_token_number = 0, 
                        max_example_number = '', 
                        min_example_similarity = 0.0, 
                        enable_thinking = True, 
                        thinking_token_budget = '', 
                        loop_detection = True, 
                        random_seed = '', 
                        confidence_recalibration_temperature = 0.0, ), ),
                type = 'content'
            )
        else:
            return ImportProjectResponse(
                project = numind.models.structured_project_response.StructuredProjectResponse(
                    id = '', 
                    name = '', 
                    description = '', 
                    template = { }, 
                    instructions = '', 
                    owner_user = '', 
                    owner_organization = '', 
                    created_at = '', 
                    updated_at = '', 
                    lock_state = True, 
                    shared = True, 
                    settings = numind.models.structured_project_settings_response.StructuredProjectSettingsResponse(
                        temperature = 0.0, 
                        top_p = 0.5, 
                        top_k = null, 
                        rasterization_dpi = null, 
                        image_width = null, 
                        preferred_modality = '', 
                        max_output_tokens = '', 
                        max_example_token_number = 0, 
                        max_example_number = '', 
                        min_example_similarity = 0.0, 
                        enable_thinking = True, 
                        thinking_token_budget = '', 
                        loop_detection = True, 
                        random_seed = '', 
                        confidence_recalibration_temperature = 0.0, ), ),
                type = 'content',
        )
        """

    def testImportProjectResponse(self):
        """Test ImportProjectResponse"""
        # inst_req_only = self.make_instance(include_optional=False)
        # inst_req_and_optional = self.make_instance(include_optional=True)


if __name__ == "__main__":
    unittest.main()
