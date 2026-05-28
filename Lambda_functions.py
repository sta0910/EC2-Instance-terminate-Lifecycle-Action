import boto3
import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    logger.info(f"Event: {json.dumps(event)}")
    
    # EventBridgeから渡されるdetailを取得
    detail = event.get("detail", {})
    
    asg_name      = detail.get("AutoScalingGroupName")
    instance_id   = detail.get("EC2InstanceId")
    hook_name     = detail.get("LifecycleHookName")
    lifecycle_token = detail.get("LifecycleActionToken")
    
    logger.info(f"Instance {instance_id} is terminating. Performing cleanup...")
    
    # ここに終了前処理を記述
    # 例: ログ収集、サービスからの登録解除、etc.
    
    # CompleteLifecycleActionを呼び出し待機状態を解除
    client = boto3.client("autoscaling")
    response = client.complete_lifecycle_action(
        LifecycleHookName=hook_name,
        AutoScalingGroupName=asg_name,
        LifecycleActionToken=lifecycle_token,
        LifecycleActionResult="CONTINUE",
        InstanceId=instance_id
    )
    
    logger.info(f"CompleteLifecycleAction response: {response}")
    return response