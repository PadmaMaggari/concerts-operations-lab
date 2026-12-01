# concerts-operations-lab

## OrderIntegrationApp (ACE 13.x / MQ 9.3)

`OrderIntegrationApp/` contains an IBM App Connect Enterprise application:

```text
MQInput (InputQueue UDP) -> Compute (OrderTransform.esql) -> MQOutput (OutputQueue UDP)
         Failure and Catch -------------------------------> OrderExceptionHandling.subflow
                                                             Trace ExceptionList
                                                             MQOutput (ErrorQueue UDP)
```

The queue-name defaults are `IN.QUEUE`, `OUT.QUEUE`, and `ERROR.QUEUE`. They are
promoted as configurable properties (`InputQueue`, `OutputQueue`, and
`ErrorQueue`) instead of being deployment-only literals. The flow uses the
integration server's MQ connectivity configuration; configure the queue
manager/connection and credentials for each environment outside the source.

The Compute module validates the order root, `OrderId`, `CustomerId`,
`TotalAmount`, and `Currency`, then emits a `ProcessedOrder`. It copies the
input message tree before replacing the body, preserving MQMD fields including
`CorrelId`. Invalid orders raise a user exception and enter the exception
subflow. The subflow writes the correlation/message IDs and `ExceptionList` to
ACE user trace, then routes the original message to `ERROR.QUEUE`.

### Build and fixture checks

From an ACE 13 command environment, build the BAR with:

```sh
./scripts/build-bar.sh
```

This runs `ibmint package` and writes the generated BAR under ignored
`build/`. Run the fixture sanity checks with Python 3 (standard library only):

```sh
python3 -m unittest discover -s tests -v
```

The fixture tests check the sample business-rule expectations; they do not
replace an ACE Toolkit/`ibmint` compile or an MQ integration test. For a runtime
smoke test, create the three local queues in the target queue manager, deploy
the BAR, and put the files in `test-data/` to `IN.QUEUE` using your standard MQ
client. The valid order should arrive on `OUT.QUEUE`; the invalid order should
arrive unchanged on `ERROR.QUEUE`, with its exception details available in ACE
user trace. Configure collection/retention of user trace according to the
environment's operational logging policy.