import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { BehaviorSubject, Observable, tap } from 'rxjs';

interface User {
  id: number;
  username: string;
  role: string;
}

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
}

@Injectable({
  providedIn: 'root'
})
export class AuthService {
  private readonly API_URL = 'http://localhost:8000/api/core/token/';
  
  // State management using RxJS BehaviorSubject
  private authState = new BehaviorSubject<AuthState>({
    user: null,
    token: localStorage.getItem('token'),
    isAuthenticated: !!localStorage.getItem('token')
  });

  public authState$ = this.authState.asObservable();

  constructor(private http: HttpClient) {}

  /**
   * Login using credentials and update the global state.
   */
  login(credentials: any): Observable<any> {
    return this.http.post<{access: string, refresh: string}>(this.API_URL, credentials).pipe(
      tap(response => {
        localStorage.setItem('token', response.access);
        this.authState.next({
          user: { id: 1, username: credentials.username, role: 'ADMIN' }, // Mock decoded token logic
          token: response.access,
          isAuthenticated: true
        });
      })
    );
  }

  logout(): void {
    localStorage.removeItem('token');
    this.authState.next({ user: null, token: null, isAuthenticated: false });
  }

  get token(): string | null {
    return this.authState.value.token;
  }
}
