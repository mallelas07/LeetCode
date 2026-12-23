#include <stdbool.h>
#include <stdlib.h>

typedef struct {
  int *data;
  int front;
  int rear;
  int size;
  int capacity;
} Queue;

Queue *createQueue(int capacity) {
  Queue *q = (Queue *)malloc(sizeof(Queue));
  q->data = (int *)malloc(capacity * sizeof(int));
  q->front = 0;
  q->rear = 0;
  q->size = 0;
  q->capacity = capacity;
  return q;
}

void enqueue(Queue *q, int x) {
  q->data[q->rear] = x;
  q->rear = (q->rear + 1) % q->capacity;
  q->size++;
}

int dequeue(Queue *q) {
  int val = q->data[q->front];
  q->front = (q->front + 1) % q->capacity;
  q->size--;
  return val;
}

int queueFront(Queue *q) { return q->data[q->front]; }

bool isQueueEmpty(Queue *q) { return q->size == 0; }

void freeQueue(Queue *q) {
  free(q->data);
  free(q);
}

typedef struct {
  Queue *q;
} MyStack;

MyStack *myStackCreate() {
  MyStack *obj = (MyStack *)malloc(sizeof(MyStack));
  obj->q = createQueue(100);
  return obj;
}

void myStackPush(MyStack *obj, int x) {
  int n = obj->q->size;
  enqueue(obj->q, x);
  for (int i = 0; i < n; i++) {
    enqueue(obj->q, dequeue(obj->q));
  }
}

int myStackPop(MyStack *obj) { return dequeue(obj->q); }

int myStackTop(MyStack *obj) { return queueFront(obj->q); }

bool myStackEmpty(MyStack *obj) { return isQueueEmpty(obj->q); }

void myStackFree(MyStack *obj) {
  freeQueue(obj->q);
  free(obj);
}