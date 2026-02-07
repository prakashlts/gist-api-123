# GitHub Gists API

A simple HTTP web server API that fetches and displays a GitHub user's publicly available Gists.

## Quick Start with Docker

1. Build the Docker image
```bash
docker build -t gist-api .
```

2. Run the container
```
docker run -p 8080:8080 gist-api
```

## Local Run
```
# create new env
python3 -m venv venv

# activate env
source venv/bin/activate

# install dependencies
pip install -r requirements.txt

# run uvicorn to start project
uvicorn src.main:app --host 0.0.0.0 --port 8080
```

### Test the API
```
curl http://localhost:8080/octocat
```

The API will return a JSON response with the user's public gists.

## API Endpoints
Get User Gists
Endpoint: GET /<username>

parameters:

- page (optional): Page number, default is 1.
- per_page (optional): Items per page (1-100), default is 30

Example:

```bash
curl http://localhost:8080/octocat
curl http://localhost:8080/octocat?page=1&per_page=10 
```

Response:

```bash
{
  "username": "octocat",
  "gists": [
    {
      "id": "391a44f57e57c603ca101363da817637",
      "description": "",
      "public": true,
      "html_url": "https://gist.github.com/octocat/391a44f57e57c603ca101363da817637",
      "files": [
        {
          "filename": "openpgp.md",
          "type": "text/markdown",
          "language": "Markdown",
          "size": 52
        }
      ],
      "created_at": "2023-01-16T00:51:21Z",
      "updated_at": "2023-01-16T00:51:21Z"
    }
  ],
  "total_count": 1
}
```


## GitHub API Documentation
[GitHub Gists API - List gists for a user](https://docs.github.com/en/rest/gists/gists?apiVersion=2022-11-28#list-gists-for-a-user)


## Running Tests

```bash
## with docker
  # Run tests in docker container
  docker run gist-api pytest tests/ -v

  ## local run
  python -m pytest tests/ -v
```



### Test Requirements

## :warning: Please read these instructions carefully and entirely first
* Clone this repository to your local machine.
* Use your IDE of choice to complete the assignment.
* When you have completed the assignment, you need to  push your code to this repository and [mark the assignment as completed by clicking here](https://app.snapcode.review/submission_links/accca0c5-0d8f-4f34-9def-1c706bc5f036).
* Once you mark it as completed, your access to this repository will be revoked. Please make sure that you have completed the assignment and pushed all code from your local machine to this repository before you click the link.

## Operability Take-Home Exercise

Welcome to the start of our recruitment process for Operability Engineers. It was great to speak to you regarding an opportunity to join the Equal Experts network!

Please write code to deliver a solution to the problems outlined below.

We appreciate that your time is valuable and do not expect this exercise to **take more than 90 minutes**. If you think this exercise will take longer than that, I **strongly** encourage you to please get in touch to ask any clarifying questions.

### Submission guidelines
**Do**
- Provide a README file in text or markdown format that documents a concise way to set up and run the provided solution.
- Take the time to read any applicable API or service docs, it may save you significant effort.
- Make your solution simple and clear. We aren't looking for overly complex ways to solve the problem since in our experience, simple and clear solutions to problems are generally the most maintainable and extensible solutions.

**Don't**

Expect the reviewer to dedicate a machine to review the test by:

- Installing software globally that may conflict with system software
- Requiring changes to system-wide configurations
- Providing overly complex solutions that need to spin up a ton of unneeded supporting dependencies. We aspire to keep our dev experiences as simple as possible (but no simpler)!
- Include identifying information in your submission. We are endeavouring to make our review process anonymous to reduce bias.

### Exercise
If you have any questions on the below exercise, please do get in touch and we’ll answer as soon as possible.

#### Build an API, test it, and package it into a container
- Build a simple HTTP web server API in any general-purpose programming language[^1] that interacts with the GitHub API and responds to requests on `/<USER>` with a list of the user’s publicly available Gists[^2].
- Create an automated test to validate that your web server API works. An example user to use as test data is `octocat`.
- Package the web server API into a docker container that listens for requests on port `8080`. You do not need to publish the resulting container image in any container registry, but we are expecting the Dockerfile in the submission.
- The solution may optionally provide other functionality (e.g. pagination, caching) but the above **must** be implemented.

Best of luck,  
Equal Experts
__________________________________________
[^1]: For example Go, Python or Ruby but not Bash or Powershell.  
[^2]: https://docs.github.com/en/rest/gists/gists?apiVersion=2022-11-28
