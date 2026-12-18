#include <nav_msgs/msg/odometry.h>
#include <rcl/rcl.h>
#include <rclc/executor.h>
#include <rclc/rclc.h>
#include <std_msgs/msg/string.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

#include "FreeRTOS.h"
#include "task.h"

#define RCCHECK(fn)                                                                \
  {                                                                                \
    rcl_ret_t temp_rc = fn;                                                        \
    if ((temp_rc != RCL_RET_OK)) {                                                 \
      printf("Failed status on line %d: %d. Aborting.\n", __LINE__, (int)temp_rc); \
      vTaskDelete(NULL);                                                           \
    }                                                                              \
  }
#define RCSOFTCHECK(fn)                                                              \
  {                                                                                  \
    rcl_ret_t temp_rc = fn;                                                          \
    if ((temp_rc != RCL_RET_OK)) {                                                   \
      printf("Failed status on line %d: %d. Continuing.\n", __LINE__, (int)temp_rc); \
    }                                                                                \
  }

rcl_publisher_t odom_publisher;
rcl_timer_t timer;
std_msgs__msg__String odom_msg;

void odom_timer_callback(rcl_timer_t* timer, int64_t last_call_time) {
  RCLC_UNUSED(last_call_time);

  if (timer != NULL) {
    odom_msg.data.data = "bello!";
    odom_msg.data.size = strlen(odom_msg.data.data);
    odom_msg.data.capacity = odom_msg.data.size + 1;
    rcl_publish(&odom_publisher, (const void*)&odom_msg, NULL);
    printf("Odom just published!\n");
  }
}

void appMain(void* argument) {
  rcl_allocator_t allocator = rcl_get_default_allocator();
  rclc_support_t support;

  rcl_init_options_t init_options = rcl_get_zero_initialized_init_options();
  RCCHECK(rcl_init_options_init(&init_options, allocator));
  RCCHECK(rcl_init_options_set_domain_id(&init_options, 88));
  RCCHECK(rclc_support_init_with_options(&support, 0, NULL, &init_options, &allocator));

  rcl_node_t node;
  RCCHECK(rclc_node_init_default(&node, "odom_node", "", &support));

  RCCHECK(rclc_publisher_init_default(&odom_publisher,
                                      &node,
                                      ROSIDL_GET_MSG_TYPE_SUPPORT(std_msgs, msg, String),
                                      "/microROS/odom"));

  RCCHECK(rclc_timer_init_default(&timer, &support, RCL_MS_TO_NS(1000), odom_timer_callback));

  rclc_executor_t executor;
  RCCHECK(rclc_executor_init(&executor, &support.context, 1, &allocator));
  RCCHECK(rclc_executor_add_timer(&executor, &timer));

  while (1) {
    rclc_executor_spin_some(&executor, RCL_MS_TO_NS(10));
    usleep(10000);
  }

  RCCHECK(rcl_publisher_fini(&odom_publisher, &node));
  RCCHECK(rcl_node_fini(&node));
}