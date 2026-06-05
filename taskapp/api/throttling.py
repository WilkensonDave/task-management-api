import random
from rest_framework.throttling import UserRateThrottle

class CreateCommentThrottle(UserRateThrottle):
    scope = "create-comment"

class projectListThrottle(UserRateThrottle):
    scope = "project"

class taskProjectThrottle(UserRateThrottle):
    scope = "task"