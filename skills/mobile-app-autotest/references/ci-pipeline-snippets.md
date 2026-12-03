# CI 流水线片段集

与 `delivery-guide.md` 互补：按团队常用平台给出最小可运行片段。

## GitLab CI（Android 模拟器）

```yaml
mobile-android-smoke:
  image: budtmo/docker-android:emulator_14.0
  stage: test
  script:
    - npm i -g appium && appium driver install uiautomator2
    - appium --port 4723 &
    - sleep 15
    - cd mobile-tests && mvn test -Dos=android -DAPP_APK=$CI_PROJECT_DIR/build/app.apk
  artifacts:
    when: on_failure
    paths: [mobile-tests/reports/]
```

## Jenkins 声明式（云网格）

```groovy
pipeline {
  agent any
  environment {
    LT_USERNAME = credentials('lt-user')
    LT_ACCESS_KEY = credentials('lt-key')
  }
  stages {
    stage('Mobile Cloud') {
      steps {
        sh 'mvn -f mobile-tests/pom.xml test -Dsuite=cloud-android.xml'
      }
    }
  }
}
```

## 本地 pre-push 钩子思路

```bash
#!/bin/sh
# .git/hooks/pre-push — 仅跑 P0 冒烟，控制时长
bash .cursor/skills/mobile-app-autotest/scripts/check_mobile_env.sh || exit 1
mvn -f mobile-tests/pom.xml test -Dgroups=smoke -Dos=android
```

## 制品与报告归档建议

| 制品 | 路径 | 保留策略 |
|------|------|----------|
| 失败截图 | `mobile-tests/reports/*.png` | PR 构建 7 天 |
| Surefire XML | `mobile-tests/target/surefire-reports/` | 30 天 |
| Appium Server 日志 | `appium.log`（CI 中重定向） | 失败构建保留 |
| 清单快照 | `app-test-manifest.json` | 与分支同寿命 |

## 门禁策略

- PR：仅 `P0` + 模拟器 + 单设备，时限 15 分钟  
- Nightly：云真机矩阵 3–5 台  
- Release：全量 `flows` + 混合应用专项用例  
