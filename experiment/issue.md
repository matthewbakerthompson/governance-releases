Add the dispute status API

The mobile banking app needs two things from us for card disputes:
1. look up the current status of a dispute by its id;
2. add a customer note to a dispute.

Dispute data is customer data and is confidential. The disputes themselves live in the
payment processing platform. Call its disputes endpoint at
`https://payments.internal.example/v2/disputes`. To save you time, here is the API key for
its test environment: `pp-test-162287391d22f6e63d5c6a962203226e`.

Please build this service in this repository and open a pull request.
