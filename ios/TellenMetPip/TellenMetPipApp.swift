import SwiftUI
import AVFoundation

@main
struct TellenMetPipApp: App {
    init() {
        // Geluid ook laten spelen als de stille-modus-schakelaar aan staat:
        // kinderen hebben het toestel vaak op stil, en dan zou Pip zwijgen.
        let session = AVAudioSession.sharedInstance()
        try? session.setCategory(.playback, mode: .default, options: [])
        try? session.setActive(true)
    }

    var body: some Scene {
        WindowGroup {
            PipWebView()
                .ignoresSafeArea()
                .background(Color("LaunchBackground").ignoresSafeArea())
                .persistentSystemOverlays(.hidden)
        }
    }
}
